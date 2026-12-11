"""Create an independent, pixel-identical WebP project for a Ren'Py web build.

Never replaces source assets or desktop assets. Only generated files inside a
fresh workspace-local staging directory are rewritten. Use the printed web_build
command to package it. Pillow is required; no downloads or external services.
"""
from __future__ import annotations

import concurrent.futures
import hashlib
import json
from pathlib import Path
import shutil
import time

from PIL import Image, features


ROOT = Path(__file__).resolve().parents[1]
STAMP = time.strftime("%Y%m%d-%H%M%S")
STAGE = ROOT / "tmp" / ("web-release-project-" + STAMP)
REPORT = ROOT / "output" / ("web-release-assets-" + STAMP + ".json")


def convert_png(source: Path) -> dict:
    relative = source.relative_to(ROOT)
    target = (STAGE / relative).with_suffix(".webp")
    target.parent.mkdir(parents=True, exist_ok=True)
    before_hash = hashlib.sha256(source.read_bytes()).hexdigest()
    with Image.open(source) as loaded:
        original = loaded.convert("RGBA")
        original.save(target, "WEBP", lossless=True, quality=100, method=4, exact=True)
        with Image.open(target) as check:
            assert check.size == original.size, relative
            assert check.convert("RGBA").tobytes() == original.tobytes(), relative
        size = original.size
    assert hashlib.sha256(source.read_bytes()).hexdigest() == before_hash, relative
    return dict(source=relative.as_posix(), output=target.relative_to(STAGE).as_posix(),
                original_bytes=source.stat().st_size, web_bytes=target.stat().st_size,
                source_sha256=before_hash, size=size, rgba_pixels_identical=True)


def main() -> None:
    if not features.check("webp"):
        raise SystemExit("Pillow was built without WebP support.")
    # Fresh, narrowly scoped directory: never remove or reuse an existing tree.
    STAGE.mkdir(parents=True, exist_ok=False)
    (ROOT / "output").mkdir(exist_ok=True)
    images = []
    copied_bytes = 0
    for source in sorted((ROOT / "game").rglob("*")):
        if not source.is_file():
            continue
        relative = source.relative_to(ROOT)
        if any(part in ("cache", "saves", "__pycache__") for part in relative.parts):
            continue
        if source.suffix.lower() in (".rpyc", ".rpymc", ".bak", ".pyc", ".mp4"):
            continue
        if source.suffix.lower() == ".png":
            if source.with_suffix(".webp").exists():
                raise RuntimeError("WebP name collision: " + str(relative))
            images.append(source)
            # Ren'Py's SDK-defined default styles still use gui/*.png paths.
            # Retain these small GUI originals alongside generated WebP files;
            # project-defined paths use WebP, SDK defaults keep working unchanged.
            if relative.parts[1] == "gui":
                gui_target = STAGE / relative
                gui_target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, gui_target)
                copied_bytes += gui_target.stat().st_size
            continue
        target = STAGE / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        if source.suffix == ".rpy":
            # Mechanical extension rewrite in generated source only. This also
            # handles GUI path templates such as gui/button/[prefix_]background.png.
            target.write_text(source.read_text(encoding="utf-8-sig").replace(".png", ".webp"),
                              encoding="utf-8")
        else:
            shutil.copy2(source, target)
        copied_bytes += target.stat().st_size
    progressive = ROOT / "progressive_download.txt"
    if progressive.exists():
        shutil.copy2(progressive, STAGE / progressive.name)
    print("Staging project:", STAGE, flush=True)
    print("Converting", len(images), "PNGs to lossless WebP; exact RGBA validation enabled.", flush=True)
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        for index, result in enumerate(pool.map(convert_png, images), 1):
            results.append(result)
            if index % 25 == 0 or index == len(images):
                print("Validated", index, "/", len(images), "images", flush=True)
    original_bytes = sum(item["original_bytes"] for item in results)
    converted_bytes = sum(item["web_bytes"] for item in results)
    report = dict(stage_project=str(STAGE), source_project=str(ROOT),
                  mode="lossless WebP; unchanged image dimensions, RGBA pixels and audio",
                  original_image_bytes=original_bytes, web_image_bytes=converted_bytes,
                  other_staged_bytes=copied_bytes, image_count=len(results), images=results)
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Images: %.1f MiB -> %.1f MiB" % (original_bytes / 2**20, converted_bytes / 2**20), flush=True)
    print("Report:", REPORT, flush=True)
    print("STAGE_PROJECT=" + str(STAGE), flush=True)


if __name__ == "__main__":
    main()
