"""Audit an itch.io ZIP and smoke-test actual Ren'Py WebAssembly in Chrome.

Uses only the Python standard library. The browser is headless, local-only, and
uses a fresh workspace profile. No page is uploaded or published.
"""
from __future__ import annotations

import argparse
import base64
import functools
import hashlib
import http.server
import io
import json
import os
from pathlib import Path
import socket
import struct
import subprocess
import threading
import time
import urllib.parse
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[1]


class CDP:
    def __init__(self, url):
        parts = urllib.parse.urlsplit(url)
        self.sock = socket.create_connection((parts.hostname, parts.port), timeout=30)
        nonce = base64.b64encode(os.urandom(16)).decode()
        request = (f"GET {parts.path} HTTP/1.1\r\nHost: {parts.netloc}\r\n"
                   f"Upgrade: websocket\r\nConnection: Upgrade\r\n"
                   f"Sec-WebSocket-Key: {nonce}\r\nSec-WebSocket-Version: 13\r\n\r\n")
        self.sock.sendall(request.encode())
        response = b""
        while not response.endswith(b"\r\n\r\n"):
            response += self.read(1)
        assert response.startswith(b"HTTP/1.1 101"), response
        expected = base64.b64encode(hashlib.sha1((nonce + "258EAFA5-E914-47DA-95CA-C5AB0DC85B11").encode()).digest())
        assert expected.lower() in response.lower()
        self.serial = 0
        self.events = []

    def read(self, length):
        chunks = bytearray()
        while len(chunks) < length:
            chunk = self.sock.recv(length - len(chunks))
            if not chunk:
                raise EOFError("Chrome closed its debugging socket")
            chunks.extend(chunk)
        return bytes(chunks)

    def send_frame(self, payload, opcode=1):
        length = len(payload)
        mask = os.urandom(4)
        header = bytes([0x80 | opcode])
        if length < 126:
            header += bytes([0x80 | length])
        elif length < 65536:
            header += bytes([0x80 | 126]) + struct.pack("!H", length)
        else:
            header += bytes([0x80 | 127]) + struct.pack("!Q", length)
        self.sock.sendall(header + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(payload)))

    def receive(self):
        payload = bytearray()
        while True:
            first, second = self.read(2)
            length = second & 127
            if length == 126:
                length = struct.unpack("!H", self.read(2))[0]
            elif length == 127:
                length = struct.unpack("!Q", self.read(8))[0]
            mask = self.read(4) if second & 128 else None
            part = self.read(length)
            if mask:
                part = bytes(b ^ mask[i % 4] for i, b in enumerate(part))
            opcode = first & 15
            if opcode == 8:
                raise EOFError("Chrome closed its debugging connection")
            if opcode == 9:
                self.send_frame(part, 10)
                continue
            payload.extend(part)
            if first & 128:
                return json.loads(payload)

    def call(self, method, **params):
        self.serial += 1
        self.send_frame(json.dumps(dict(id=self.serial, method=method, params=params)).encode())
        while True:
            message = self.receive()
            if message.get("id") == self.serial:
                if "error" in message:
                    raise RuntimeError(message["error"])
                return message.get("result", {})
            self.events.append(message)

    def evaluate(self, expression, await_promise=False):
        reply = self.call("Runtime.evaluate", expression=expression,
                          awaitPromise=await_promise, returnByValue=True, timeout=45000)
        if "exceptionDetails" in reply:
            raise RuntimeError(reply["exceptionDetails"])
        return reply.get("result", {}).get("value")

    def python(self, source):
        # Keep a strong JS reference while CDP awaits it. A language change
        # frees caches and can otherwise collect an unrooted awaited promise.
        return self.evaluate("window.__td_verify_promise = window.renpy_exec(" + json.dumps(source) + ")", True)

    def screenshot(self, target):
        data = self.call("Page.captureScreenshot", format="png", captureBeyondViewport=False)
        target.write_bytes(base64.b64decode(data["data"]))

    def tap_game(self, x, y):
        bounds = self.evaluate("(() => {let r=document.querySelector('canvas').getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height}})()")
        scale = min(bounds["w"] / 1920, bounds["h"] / 1080)
        px = bounds["x"] + (bounds["w"] - 1920 * scale) / 2 + x * scale
        py = bounds["y"] + (bounds["h"] - 1080 * scale) / 2 + y * scale
        self.call("Input.dispatchTouchEvent", type="touchStart", touchPoints=[dict(x=px, y=py)])
        self.call("Input.dispatchTouchEvent", type="touchEnd", touchPoints=[])
        time.sleep(0.7)


def audit(release):
    archive_path = Path(str(release) + ".zip")
    with zipfile.ZipFile(archive_path) as archive:
        entries = [entry for entry in archive.infolist() if not entry.is_dir()]
        total = sum(entry.file_size for entry in entries)
        largest = max(entries, key=lambda entry: entry.file_size)
        assert total < 500_000_000, f"Extracted size too large: {total}"
        assert largest.file_size < 200_000_000, largest.filename
        assert len(entries) <= 1000, len(entries)
        assert max(len(entry.filename) for entry in entries) <= 240
        assert "index.html" in archive.namelist()
        for entry in entries:
            assert not any(part in ("tests", "tmp", "tools", "output", "source_chroma")
                           for part in Path(entry.filename).parts), entry.filename
        with zipfile.ZipFile(io.BytesIO(archive.read("game.zip"))) as inner:
            names = inner.namelist()
            forbidden = ("tests/", "tools/", "tmp/", "output/", "參考檔案/")
            assert not any(name.startswith(forbidden) for name in names)
            assert not any("和ai的對話紀錄" in name for name in names)
            manifest = inner.read("game/renpyweb_remote_files.txt").decode("utf-8").splitlines()
            for relative in manifest[::2]:
                assert (release / "game" / relative).is_file(), relative
    return dict(zip_path=str(archive_path), zip_bytes=archive_path.stat().st_size,
                extracted_bytes=total, files=len(entries), largest=largest.filename,
                largest_bytes=largest.file_size, package_limits_passed=True)


def browser_smoke(release, results_dir):
    browsers = [Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
                Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")]
    browser = next((path for path in browsers if path.is_file()), None)
    if browser is None:
        raise RuntimeError("No Chrome or Edge browser found")
    requests_failed = []

    class Handler(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def send_error(self, code, message=None, explain=None):
            requests_failed.append([code, self.path])
            super().send_error(code, message, explain)

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Handler, directory=str(release)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    profile = ROOT / "tmp" / ("web-browser-profile-" + time.strftime("%Y%m%d-%H%M%S"))
    profile.mkdir(exist_ok=False)
    browser_log = (results_dir / "browser-stderr.log").open("wb")
    process = subprocess.Popen([str(browser), "--headless=new", "--no-first-run", "--no-default-browser-check",
        "--disable-extensions", "--disable-background-networking", "--disable-component-update", "--disable-sync",
        "--hide-scrollbars", "--window-size=1280,720", "--force-device-scale-factor=1",
        "--remote-debugging-port=0", "--user-data-dir=" + str(profile), "about:blank"],
        stdout=browser_log, stderr=browser_log, creationflags=subprocess.CREATE_NO_WINDOW)
    client = None
    try:
        port_file = profile / "DevToolsActivePort"
        deadline = time.monotonic() + 30
        while not port_file.exists():
            if process.poll() is not None or time.monotonic() > deadline:
                raise RuntimeError("Headless browser did not start; see browser-stderr.log")
            time.sleep(0.2)
        port = int(port_file.read_text().splitlines()[0])
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list", timeout=10) as response:
            targets = json.load(response)
        client = CDP(next(target["webSocketDebuggerUrl"] for target in targets if target["type"] == "page"))
        client.call("Runtime.enable")
        client.call("Page.enable")
        client.call("Page.navigate", url=f"http://127.0.0.1:{server.server_port}/index.html")
        deadline = time.monotonic() + 90
        while not client.evaluate("typeof window.renpy_exec === 'function'"):
            if time.monotonic() > deadline:
                raise RuntimeError("Ren'Py browser bridge did not load")
            time.sleep(0.5)
        print("Browser: waiting for actual WebAssembly game initialization...", flush=True)
        initialized = client.evaluate("Promise.race([window.renpy_exec('result = len(renpy.get_registered_image_attributes()) if False else 123'),new Promise((_, reject)=>setTimeout(()=>reject(new Error('WASM initialization timeout')),40000))])", True)
        assert initialized == 123
        clean_screens = ("td_frontend_menu", "td_opening_card_screen", "td_opening_cinematic_screen",
                         "td_opening_skip_finisher_screen", "td_title_menu", "tower_defence_game")
        setup = "\n".join("renpy.hide_screen(%r)" % name for name in clean_screens)
        setup += "\nrenpy.session['td_opening_sequence_shown'] = True\ntd_frontend_unlock()\nrenpy.show_screen('td_title_menu')\nrenpy.restart_interaction()\nresult = True"
        assert client.python(setup)
        time.sleep(3)
        client.screenshot(results_dir / "web-title-chinese.png")
        assert client.python("renpy.change_language('english')\nrenpy.show_screen('td_title_menu')\nrenpy.restart_interaction()\nresult = True")
        time.sleep(2)
        client.screenshot(results_dir / "web-title-english.png")
        # Enter through real script labels. Merely show_screen-ing a battle on
        # top of the startup interaction cannot produce a valid resume point:
        # loading correctly returns to that original startup script instead.
        assert client.python("renpy.store.td_prologue_seen = True\nrenpy.store.td_tutorial_completed = True\nrenpy.store.td_unlocked_chapter = 2\nrenpy.restart_interaction()\nresult = True")
        client.tap_game(420, 550)
        assert client.python("result = bool(renpy.get_screen('td_chapter_menu'))")
        client.tap_game(700, 560)
        for _ in range(10):
            if client.python("result = bool(renpy.get_screen('tower_defence_game'))"):
                break
            assert client.python("renpy.store.td_story_skipping = True\nresult = bool(renpy.get_screen('td_story_scene') or renpy.get_screen('td_world_map_scene'))")
            client.tap_game(960, 520)
        assert client.python("result = bool(renpy.get_screen('tower_defence_game'))")
        assert client.python("td_game.gold = 5000\ntd_build_tower('arrow')\ntd_game.start_wave()\nrenpy.restart_interaction()\nresult = True")
        print("Browser: real campaign battle entered; testing touch save/load...", flush=True)
        time.sleep(4)
        battle = client.python("result = dict(towers=len(td_game.built_towers()), enemies=len(td_game.enemies), screen=bool(renpy.get_screen('tower_defence_game')))" )
        assert battle["towers"] == 1 and battle["screen"], battle
        client.screenshot(results_dir / "web-battle-english.png")
        # Mobile-sized viewport is a layout check, not a real-phone certification.
        client.call("Emulation.setDeviceMetricsOverride", width=844, height=390, deviceScaleFactor=1, mobile=True)
        time.sleep(2)
        client.screenshot(results_dir / "web-mobile-sized-battle.png")
        # A fresh browser profile isolates these saves from real player data.
        # Exercise the real touch UI, not just the Python save API.
        assert client.python("td_game.game_speed = 1.0\ntd_game.gold = 2333\nrenpy.restart_interaction()\nresult = True")
        client.tap_game(1798, 130)
        assert client.python("result = bool(renpy.get_screen('td_pause_menu'))"), "Settings tap did not open menu"
        paused = client.python("result = (td_game.gold, td_game.spawn_timer, [enemy.distance for enemy in td_game.enemies])")
        time.sleep(1)
        assert client.python("result = (td_game.gold, td_game.spawn_timer, [enemy.distance for enemy in td_game.enemies])") == paused
        assert client.python("td_game.game_speed = 0.0\nresult = True")
        client.screenshot(results_dir / "web-mobile-settings.png")
        client.tap_game(420, 203)
        client.tap_game(420, 400)
        time.sleep(2)
        assert client.python("result = renpy.can_load('1-1')"), "Touch save did not create slot 1"
        client.screenshot(results_dir / "web-mobile-saved-slot.png")
        assert client.python("td_game.gold = 987\nresult = True")
        client.tap_game(925, 203)
        client.tap_game(420, 400)
        if client.python("result = bool(renpy.get_screen('confirm'))"):
            client.screenshot(results_dir / "web-mobile-load-confirm.png")
            client.tap_game(694, 628)
        time.sleep(2)
        restored = client.python("result = dict(gold=td_game.gold, towers=len(td_game.built_towers()), menu=bool(renpy.get_screen('td_pause_menu')))")
        assert restored["gold"] == 2333 and restored["towers"] == 1, restored
        client.screenshot(results_dir / "web-mobile-restored-battle.png")
        assert client.python("result = not TD_OPENING_EXTRA_SFX"), "Opening attack overlay is still enabled"
        print("Browser: touch save/load passed; checking persistence after page reload...", flush=True)
        client.call("Page.reload", ignoreCache=True)
        time.sleep(3)
        deadline = time.monotonic() + 60
        while not client.evaluate("typeof window.renpy_exec === 'function'"):
            if time.monotonic() > deadline:
                raise RuntimeError("Game bridge did not reload")
            time.sleep(0.5)
        assert client.python(setup)
        time.sleep(2)
        assert client.python("result = renpy.can_load('1-1')"), "Save disappeared after reloading the page"
        client.tap_game(1798, 48)
        assert client.python("result = bool(renpy.get_screen('td_pause_menu'))")
        client.tap_game(925, 203)
        client.tap_game(420, 400)
        if client.python("result = bool(renpy.get_screen('confirm'))"):
            client.tap_game(694, 628)
        time.sleep(2)
        persisted = client.python("result = dict(gold=td_game.gold, towers=len(td_game.built_towers()), battle=bool(renpy.get_screen('tower_defence_game')))")
        assert persisted == dict(gold=2333, towers=1, battle=True), persisted
        client.screenshot(results_dir / "web-mobile-persisted-battle.png")
        # Exercise the post-25 rules in the actual WebAssembly runtime too.
        # This runs after persistence checks, in the same disposable profile.
        engineering = client.python("""
td_chapter_stars[25] = 3
td_level4_tower_unlocks.clear()
td_level4_blueprint_inventory[23] = True
renpy.store.td_meta_barracks = 7
assert not td_use_level4_blueprint(23, 'barracks')
renpy.store.td_meta_barracks = 8
assert not td_use_level4_blueprint(23, 'arrow')
assert td_use_level4_blueprint(23, 'barracks')
renpy.store.td_selected_boss = None
td_recruited_bosses.update({key: True for key in ('warlord', 'desert_princess', 'shadow_general')})
renpy.store.td_barracks_boss_slots = ['warlord', 'desert_princess', 'shadow_general', None, None]
renpy.store.td_game = TDGame(26)
td_game.gold = 99999
for site in td_game.sites[:4]:
    td_game.selected_site = site.key
    td_game.build_tower('barracks')
    site.tower.level = 4
td_game.sync_soldiers()
td_game.sync_garrison_heroes()
td_game.clear_selection()
td_game.update(2.5)
td_game.game_speed = 0.0
renpy.restart_interaction()
result = dict(sites=len(td_game.sites), guards=len(td_game.soldiers), commanders=len(td_game.garrison_heroes), fixed_kind=TD_LEVEL4_BLUEPRINTS[23]['kind'])
""")
        assert engineering == dict(sites=6, guards=13, commanders=3, fixed_kind="barracks"), engineering
        time.sleep(2)
        client.screenshot(results_dir / "web-fourth-guard-commanders.png")
        # Exit the real call-screen through its Return action. Hiding the
        # active call-screen through the JS bridge is not a valid UI route.
        client.tap_game(1850, 40)
        assert client.python("result = bool(renpy.get_screen('td_title_menu'))")
        assert client.python("""
renpy.store.td_hero_menu_tutorial_stage = 0
renpy.store.td_equipment_tutorial_stage = 0
td_item_acquired_queue[:] = []
renpy.store.td_orc_engineering_tutorial_seen = False
renpy.restart_interaction()
result = True
""")
        client.tap_game(265, 670)
        time.sleep(1)
        assert client.python("result = bool(renpy.get_screen('td_orc_engineering_tutorial'))")
        client.screenshot(results_dir / "web-orc-engineering-tutorial.png")
        assert client.python("""
renpy.hide_screen('td_orc_engineering_tutorial')
renpy.store.td_orc_engineering_tutorial_seen = True
renpy.store.td_boss_barracks_unlocked = True
renpy.restart_interaction()
result = True
""")
        client.tap_game(960, 775)
        time.sleep(1)
        assert client.python("result = bool(renpy.get_screen('td_barracks_garrison_menu'))")
        # Move commander 1 down using the actual touch arrow.
        client.tap_game(840, 300)
        assert client.python("result = td_barracks_boss_slots[:2]") == ["desert_princess", "warlord"]
        client.screenshot(results_dir / "web-commander-order-touch.png")
        exceptions = [event for event in client.events if event.get("method") == "Runtime.exceptionThrown"]
        assert not exceptions, exceptions
        assert not requests_failed, requests_failed
        return dict(webassembly_initialized=True, battle=battle, missing_http_files=requests_failed,
                    runtime_exceptions=exceptions, mobile_viewport_only=True,
                    touch_settings_save_load_passed=True, restored=restored,
                    page_reload_save_load_passed=True, persisted=persisted,
                    orc_engineering=engineering, commander_order_touch_passed=True,
                    opening_extra_attack_overlay_disabled=True)
    except Exception:
        if client:
            try:
                client.screenshot(results_dir / "web-failure.png")
                (results_dir / "browser-events.json").write_text(json.dumps(client.events, ensure_ascii=False, indent=2), encoding="utf-8")
            except Exception:
                pass
        raise
    finally:
        if client:
            client.sock.close()
        process.terminate()
        try:
            process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            process.kill()
        browser_log.close()
        server.shutdown()
        server.server_close()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("release", type=Path)
    parser.add_argument("--audit-only", action="store_true")
    args = parser.parse_args()
    release = args.release.resolve()
    assert release.is_relative_to(ROOT / "output"), release
    results_dir = ROOT / "output" / (release.name + "-checks")
    results_dir.mkdir(exist_ok=True)
    report = audit(release)
    print(json.dumps(report, ensure_ascii=False, indent=2), flush=True)
    if not args.audit_only:
        report["browser"] = browser_smoke(release, results_dir)
    (results_dir / "verification.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print("PASS: release checks completed.", flush=True)


if __name__ == "__main__":
    main()
