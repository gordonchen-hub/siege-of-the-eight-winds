"""One-shot helpers used to prepare the complete English Ren'Py catalog."""

from __future__ import annotations

import argparse
import ast
from collections import Counter
import json
import re
import ssl
import time
import urllib.parse
import urllib.request
from pathlib import Path

import certifi


CJK_RE = re.compile(r"[\u3400-\u9fff]")
TRANSLATION_PAIR_RE = re.compile(
    r'(?m)^(?P<indent>\s*)old (?P<old>"(?:\\.|[^"\\])*")\s*\n'
    r'(?P=indent)new (?P<new>"(?:\\.|[^"\\])*")\s*$'
)
PROTECTED_RE = re.compile(
    r"\{[^{}]*\}|\[[^\[\]]*\]|%(?:\([^)]+\))?[#0 +\-]?(?:\d+|\*)?(?:\.\d+)?[diouxXeEfFgGcrs%]"
)

GLOSSARY = {
    "九霄臨淵": "Jiuxiao Linyuan",
    "九霄鎮嶽": "Jiuxiao Zhenyue",
    "長春真人": "Master Changchun",
    "盛中正朝": "Central Zheng Dynasty",
    "聖京雄關": "Sacred Capital Pass",
    "盛京": "Shengjing",
    "中正霸王令": "Overlord Seal",
    "鐵匠之心": "Forge Heart",
    "魘刃": "Yanren",
    "希爾芙麗雅": "Sylvelia",
    "伊莉莎白": "Elizabeth",
    "卡蜜拉": "Carmilla",
    "莉莉絲": "Lilith",
    "鴉": "Crow",
}

POLISH_REPLACEMENTS = (
    # Keep English prose and UI labels on ASCII punctuation. The compact CJK
    # font intentionally omits several Western presentation glyphs (notably
    # U+00B7), which used to render as empty boxes in the English interface.
    ("——", "--"),
    ("・", " - "),
    ("·", " - "),
    ("｜", " | "),
    ("：", ": "),
    ("×", "x"),
    ("→", "->"),
    ("÷", "/"),
    ("＝", "="),
    ("…", "..."),
    ("—", "--"),
    ("◆", ">"),
    ("“", '"'),
    ("”", '"'),
    ("‘", "'"),
    ("’", "'"),
    ("「", '"'),
    ("」", '"'),
    ("『", '"'),
    ("』", '"'),
    ("\u200b", ""),
    ("\u200c", ""),
    ("\u200d", ""),
    ("\ufeff", ""),
    ("  -  ", " - "),
    (" -  ", " - "),
    ("  - ", " - "),
    ("soldier camps", "barracks"),
    ("Soldier camps", "Barracks"),
    ("soldier camp", "barracks"),
    ("Soldier camp", "Barracks"),
    ("Soldier Camp", "Barracks"),
    ("magic tables", "magic towers"),
    ("Magic tables", "Magic Towers"),
    ("magic table", "magic tower"),
    ("Magic Table", "Magic Tower"),
    ("Magic table", "Magic Tower"),
    ("magic platforms", "magic towers"),
    ("Magic platforms", "Magic Towers"),
    ("magic platform", "magic tower"),
    ("Magic Platform", "Magic Tower"),
    ("big turrets", "cannon towers"),
    ("Big turrets", "Cannon Towers"),
    ("big turret", "cannon tower"),
    ("Big turret", "Cannon Tower"),
    ("machine workshops", "tower workshops"),
    ("Machine workshops", "Tower Workshops"),
    ("machine workshop", "tower workshop"),
    ("Machine workshop", "Tower Workshop"),
    ("machines", "towers"),
    ("Machines", "Towers"),
    ("machine", "tower"),
    ("Machine", "Tower"),
    ("food lanes", "supply routes"),
    ("Food lanes", "Supply Routes"),
    ("food lane", "supply route"),
    ("Food lane", "Supply Route"),
    ("food channels", "supply routes"),
    ("Food channels", "Supply Routes"),
    ("food channel", "supply route"),
    ("Food channel", "Supply Route"),
    ("food road", "supply route"),
    ("Food road", "Supply Route"),
    ("production drawings", "blueprints"),
    ("Production drawings", "Blueprints"),
    ("fort drawings", "fort blueprints"),
    ("Fort drawings", "Fort Blueprints"),
    ("four drawings", "four blueprints"),
    ("Four drawings", "Four Blueprints"),
    ("this drawing", "this blueprint"),
    ("This drawing", "This blueprint"),
    ("the drawing", "the blueprint"),
    ("The drawing", "The blueprint"),
    ("Unknown drawing", "Unknown Blueprint"),
    ("additional drawings", "an additional blueprint"),
    ("each drawing", "each blueprint"),
    ("other drawings", "other blueprints"),
    ("level 4 drawing", "Tier IV Blueprint"),
    ("Level 4 drawing", "Tier IV Blueprint"),
    ("Amethyst drawing", "Amethyst Blueprint"),
    ("gold-plated drawing", "Gold Blueprint"),
    ("Drawings also", "Blueprints also"),
    ("identifiable drawings", "identifiable blueprints"),
    ("Kafei", "Khafi"),
    ("Caffey", "Khafi"),
    ("Kafi", "Khafi"),
    ("Black Steel", "Blacksteel"),
    ("black steel", "blacksteel"),
    ("King City Gold Coins", "Royal Gold"),
    ("King City Gold Coin", "Royal Gold"),
    ("King City gold coins", "Royal Gold"),
    ("King City gold coin", "Royal Gold"),
    ("royal city gold coins", "Royal Gold"),
    ("Royal city gold coins", "Royal Gold"),
    ("God's Arm Crossbow Formation", "Divine Arm Crossbow"),
    ("God's Arm Crossbow Array", "Divine Arm Crossbow"),
    ("Overlord's Order", "Overlord Seal"),
    ("King of Hell's Pen", "Yama's Brush"),
    ("King of Hell Pen", "Yama's Brush"),
    ("Drawing Description", "Blueprint Details"),
    ("tower armor", "mechanical armor"),
    ("Prop box", "Item Box"),
    ("prop box", "Item Box"),
    ("battle line sword", "Frontline Sword"),
    ("battle line armor", "Frontline Armor"),
    ("Battlefront Boots", "Frontline Boots"),
    ("Central Zheng Dynasty", "Central Empire"),
    ("the Central Zheng Dynasty", "the Central Empire"),
    ("King City", "capital"),
    ("royal city", "capital"),
    ("Royal city", "Capital"),
    ("three-star", "three stars"),
    ("Three-star", "Three stars"),
    ("Samsung", "three stars"),
)


def contains_cjk(value: str) -> bool:
    return bool(CJK_RE.search(value))


def wrap_cjk_literals(text: str) -> tuple[str, int]:
    """Wrap CJK string literals in _(), while leaving comments untouched."""
    output: list[str] = []
    index = 0
    wrapped = 0
    length = len(text)

    while index < length:
        char = text[index]
        if char == "#":
            newline = text.find("\n", index)
            if newline < 0:
                output.append(text[index:])
                break
            output.append(text[index : newline + 1])
            index = newline + 1
            continue

        if char not in ("'", '"'):
            output.append(char)
            index += 1
            continue

        quote = char
        triple = text.startswith(quote * 3, index)
        delimiter = quote * (3 if triple else 1)
        end = index + len(delimiter)
        while end < length:
            if text.startswith(delimiter, end):
                end += len(delimiter)
                break
            if text[end] == "\\":
                end += 2
            else:
                end += 1

        token = text[index:end]
        content = token[len(delimiter) : -len(delimiter)] if end <= length else token
        prefix = "".join(output[-8:])
        already_translatable = prefix.rstrip().endswith("_(")
        if contains_cjk(content) and not already_translatable:
            output.extend(("_(", token, ")"))
            wrapped += 1
        else:
            output.append(token)
        index = end

    return "".join(output), wrapped


def wrap_project(project: Path, dry_run: bool) -> None:
    total = 0
    for path in sorted((project / "game").glob("*.rpy")):
        if path.name in {"testcases.rpy"}:
            continue
        source = path.read_text(encoding="utf-8-sig")
        rewritten, count = wrap_cjk_literals(source)
        if count:
            print(f"{path.name}: {count}")
            total += count
            if not dry_run:
                path.write_text(rewritten, encoding="utf-8", newline="\n")
    print(f"TOTAL: {total}")


def protect_text(source: str) -> tuple[str, dict[str, str]]:
    protected: dict[str, str] = {}

    def stash(value: str) -> str:
        token = f"ZXQKEEP{len(protected):04d}QXZ"
        protected[token] = value
        return token

    for chinese, english in sorted(GLOSSARY.items(), key=lambda item: -len(item[0])):
        if chinese in source:
            token = stash(english)
            source = source.replace(chinese, token)
    source = PROTECTED_RE.sub(lambda match: stash(match.group(0)), source)
    return source, protected


def restore_text(translated: str, protected: dict[str, str]) -> str:
    for token, value in protected.items():
        translated = re.sub(re.escape(token), lambda _match, v=value: v, translated, flags=re.IGNORECASE)
    return translated


def google_translate(source: str) -> str:
    protected_source, protected = protect_text(source)
    ssl_context = ssl.create_default_context(cafile=certifi.where())
    providers = (
        ("https://translate.googleapis.com/translate_a/single", "gtx"),
        ("https://clients5.google.com/translate_a/t", "dict-chrome-ex"),
        ("https://translate.google.com/translate_a/t", "dict-chrome-ex"),
    )
    errors: list[Exception] = []
    for endpoint, client in providers:
        data = urllib.parse.urlencode(
            {
                "client": client,
                "sl": "zh-TW",
                "tl": "en",
                "dj": "1",
                "dt": "t",
                "q": protected_source,
            }
        ).encode("utf-8")
        request = urllib.request.Request(
            endpoint,
            data=data,
            headers={"User-Agent": "Mozilla/5.0"},
        )
        try:
            with urllib.request.urlopen(request, timeout=30, context=ssl_context) as response:
                payload = json.loads(response.read().decode("utf-8"))
            if isinstance(payload, dict):
                translated = "".join(
                    sentence.get("trans", "") for sentence in payload.get("sentences", [])
                )
            else:
                translated = "".join(part[0] for part in payload[0] if part and part[0])
            if translated:
                return restore_text(translated, protected)
        except Exception as exc:
            errors.append(exc)
    raise errors[-1] if errors else RuntimeError("No translation provider returned text")


def google_translate_batch(sources: list[str]) -> list[str]:
    if len(sources) == 1:
        return [google_translate(sources[0])]
    separators = [f"[ZXQSEPARATOR{index:04d}QXZ]" for index in range(len(sources) - 1)]
    combined_parts: list[str] = []
    for index, source in enumerate(sources):
        combined_parts.append(source)
        if index < len(separators):
            combined_parts.append("\n" + separators[index] + "\n")
    translated = google_translate("".join(combined_parts))
    separator_re = re.compile(
        r"\s*\[ZXQSEPARATOR\d{4}QXZ\]\s*", re.IGNORECASE
    )
    results = separator_re.split(translated)
    if len(results) != len(sources):
        raise RuntimeError(
            f"Batch separator mismatch: expected {len(sources)}, got {len(results)}"
        )
    return [result.strip() for result in results]


def make_batches(strings: list[str], max_items: int = 24, max_chars: int = 3600) -> list[list[str]]:
    batches: list[list[str]] = []
    current: list[str] = []
    current_chars = 0
    for value in strings:
        extra = len(value) + 28
        if current and (len(current) >= max_items or current_chars + extra > max_chars):
            batches.append(current)
            current = []
            current_chars = 0
        current.append(value)
        current_chars += extra
    if current:
        batches.append(current)
    return batches


def translate_catalog(project: Path) -> None:
    cache_path = project / ".tmp" / "english_translation_cache.json"
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    if cache_path.exists():
        cache = json.loads(cache_path.read_text(encoding="utf-8"))
    else:
        cache = {}

    catalog_paths = sorted((project / "game" / "tl" / "english").glob("*.rpy"))
    pending: list[str] = []
    repair_individually: list[str] = []
    for path in catalog_paths:
        content = path.read_text(encoding="utf-8-sig")
        for match in TRANSLATION_PAIR_RE.finditer(content):
            old = ast.literal_eval(match.group("old"))
            new = ast.literal_eval(match.group("new"))
            if not contains_cjk(old):
                continue
            if contains_cjk(new):
                repair_individually.append(old)
                cache.pop(old, None)
            elif (not new or new == old) and old not in cache:
                pending.append(old)

    repair_individually = list(dict.fromkeys(repair_individually))
    pending = list(dict.fromkeys(pending))
    all_pending = repair_individually + [value for value in pending if value not in repair_individually]
    batches = [[value] for value in repair_individually] + make_batches(
        [value for value in pending if value not in repair_individually]
    )
    print(
        f"Pending translations: {len(all_pending)} in {len(batches)} batches "
        f"({len(repair_individually)} individual repairs)",
        flush=True,
    )
    completed = 0
    for batch_number, batch in enumerate(batches, 1):
        for attempt in range(5):
            try:
                translated_batch = google_translate_batch(batch)
                cache.update(zip(batch, translated_batch))
                break
            except Exception as exc:
                if attempt == 4:
                    raise RuntimeError(
                        f"Translation failed for batch beginning with: {batch[0]!r}"
                    ) from exc
                time.sleep(8.0 * (attempt + 1))
        completed += len(batch)
        cache_path.write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8")
        print(
            f"Translated {completed}/{len(all_pending)} (batch {batch_number}/{len(batches)})",
            flush=True,
        )
        time.sleep(0.5)

    for path in catalog_paths:
        content = path.read_text(encoding="utf-8-sig")

        def replace_pair(match: re.Match[str]) -> str:
            old = ast.literal_eval(match.group("old"))
            new = ast.literal_eval(match.group("new"))
            if contains_cjk(old) and (not new or new == old or contains_cjk(new)) and old in cache:
                new = cache[old]
            indent = match.group("indent")
            return f"{indent}old {json.dumps(old, ensure_ascii=False)}\n{indent}new {json.dumps(new, ensure_ascii=False)}"

        rewritten = TRANSLATION_PAIR_RE.sub(replace_pair, content)
        path.write_text(rewritten, encoding="utf-8", newline="\n")


def audit_catalog(project: Path) -> None:
    problems: list[str] = []
    translated = 0
    allowed_display_symbols = {"★", "✓", "□", "⬆", "⬇"}
    for path in sorted((project / "game" / "tl" / "english").glob("*.rpy")):
        content = path.read_text(encoding="utf-8-sig")
        for match in TRANSLATION_PAIR_RE.finditer(content):
            old = ast.literal_eval(match.group("old"))
            new = ast.literal_eval(match.group("new"))
            if not contains_cjk(old):
                continue
            translated += 1
            location = f"{path.name}:{content.count(chr(10), 0, match.start()) + 1}"
            if not new or new == old:
                problems.append(f"{location}: untranslated")
            if contains_cjk(new):
                problems.append(f"{location}: English text still contains CJK")
            unsupported = sorted(
                {char for char in new if ord(char) > 127 and char not in allowed_display_symbols}
            )
            if unsupported:
                problems.append(
                    f"{location}: non-ASCII English punctuation/symbols {unsupported}"
                )
            old_tokens = Counter(PROTECTED_RE.findall(old))
            new_tokens = Counter(PROTECTED_RE.findall(new))
            missing_tokens = old_tokens - new_tokens
            if missing_tokens:
                problems.append(
                    f"{location}: missing protected tokens {dict(missing_tokens)}"
                )
    print(f"Audited {translated} translated CJK strings; problems: {len(problems)}")
    for problem in problems:
        print(problem)
    if problems:
        raise SystemExit(1)


def polish_catalog(project: Path) -> None:
    changed_strings = 0
    for path in sorted((project / "game" / "tl" / "english").glob("*.rpy")):
        content = path.read_text(encoding="utf-8-sig")

        def replace_pair(match: re.Match[str]) -> str:
            nonlocal changed_strings
            old = ast.literal_eval(match.group("old"))
            new = ast.literal_eval(match.group("new"))
            polished = new
            for before, after in POLISH_REPLACEMENTS:
                polished = polished.replace(before, after)
            if polished != new:
                changed_strings += 1
            indent = match.group("indent")
            return (
                f"{indent}old {json.dumps(old, ensure_ascii=False)}\n"
                f"{indent}new {json.dumps(polished, ensure_ascii=False)}"
            )

        rewritten = TRANSLATION_PAIR_RE.sub(replace_pair, content)
        path.write_text(rewritten, encoding="utf-8", newline="\n")
    print(f"Polished terminology in {changed_strings} strings")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("project", type=Path)
    parser.add_argument("--wrap", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--translate-catalog", action="store_true")
    parser.add_argument("--audit-catalog", action="store_true")
    parser.add_argument("--polish-catalog", action="store_true")
    args = parser.parse_args()
    project = args.project.resolve()
    if args.wrap:
        wrap_project(project, args.dry_run)
    if args.translate_catalog:
        translate_catalog(project)
    if args.audit_catalog:
        audit_catalog(project)
    if args.polish_catalog:
        polish_catalog(project)


if __name__ == "__main__":
    main()
