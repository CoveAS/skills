#!/usr/bin/env python3
"""Build slide decks from deck data files.

Usage: python3 build.py --root PROJECT DECK.json [DECK.json ...]

Each DECK.json becomes DECK.html next to it. The build reads the code lines
from the files under PROJECT, so the slides show the real code.
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE / "template.html"
START = "<!-- ===== FILL IN: deck data."
END = "<!-- ===== END FILL IN ===== -->"
LABELS = ("given", "when", "then")
LANGS = {".php": "php", ".js": "js", ".html": "html", ".css": "css", ".sql": "sql",
         ".json": "json", ".md": "markdown", ".sh": "bash", ".py": "python"}
CUT = "…"


class DeckError(Exception):
    pass


def parse_range(r, where):
    m = re.fullmatch(r"\s*(\d+)\s*(?:-\s*(\d+)\s*)?", str(r))
    if not m:
        raise DeckError(f"{where}: range {r!r} is not like 12 or 12-20")
    a, b = int(m[1]), int(m[2] or m[1])
    if a < 1 or b < a:
        raise DeckError(f"{where}: range {r!r} is empty")
    return a, b


def dedent(lines):
    """Remove the indent that all non-blank lines share."""
    widths = [len(l) - len(l.lstrip()) for l in lines if l.strip()]
    cut = min(widths, default=0)
    return [l[cut:] for l in lines]


def resolve_code(code, root, where):
    """Turn a code reference into {caption, lang, text, numbers}."""
    if "file" in code:
        path = root / code["file"]
        if not path.is_file():
            raise DeckError(f"{where}: no file {code['file']}")
        source = path.read_text(encoding="utf-8").split("\n")
        if not code.get("lines"):
            raise DeckError(f"{where}: give lines for {code['file']}")
        ranges = [parse_range(r, where) for r in code["lines"]]
        for (a, b), (c, _) in zip(ranges, ranges[1:]):
            if c <= b:
                raise DeckError(f"{where}: ranges {a}-{b} and {c} are not in order")
        lines, numbers = [], []
        for i, (a, b) in enumerate(ranges):
            if b > len(source):
                raise DeckError(f"{where}: {code['file']} has {len(source)} lines, range ends at {b}")
            if i:
                lines.append(None)
                numbers.append(None)
            lines.extend(source[a - 1:b])
            numbers.extend(range(a, b + 1))
        body = dedent([l for l in lines if l is not None])
        it = iter(body)
        text = "\n".join(CUT if l is None else next(it).rstrip() for l in lines)
        return {
            "caption": code.get("caption", code["file"]),
            "lang": code.get("lang", LANGS.get(path.suffix, "text")),
            "text": text,
            "numbers": numbers,
        }
    if "text" in code:
        if not code.get("caption"):
            raise DeckError(f"{where}: literal code needs a caption, for example the command")
        text = code["text"].strip("\n")
        return {"caption": code["caption"], "lang": code.get("lang", "text"), "text": text,
                "numbers": list(range(1, text.count("\n") + 2))}
    raise DeckError(f"{where}: code needs file and lines, or caption and text")


def resolve(deck, root):
    for key in ("title", "turns", "explain"):
        if not deck.get(key):
            raise DeckError(f"deck needs {key}")
    out = {"title": deck["title"], "subtitle": deck.get("subtitle", ""), "turns": [], "explain": deck["explain"]}
    for t, turn in enumerate(deck["turns"], 1):
        extra = set(turn) - set(LABELS)
        if extra:
            raise DeckError(f"turn {t}: unknown keys {sorted(extra)}")
        built = {}
        for label in LABELS:
            parts = turn.get(label)
            if not parts:
                raise DeckError(f"turn {t}: needs at least one {label}")
            built[label] = []
            for p, part in enumerate(parts, 1):
                where = f"turn {t} {label} {p}"
                if not part.get("text"):
                    raise DeckError(f"{where}: needs text")
                item = {"text": part["text"]}
                if part.get("code") and part.get("image"):
                    raise DeckError(f"{where}: give code or image, not both")
                if part.get("code"):
                    item["code"] = resolve_code(part["code"], root, where)
                    focus = part.get("focus", [])
                    shown = {n for n in item["code"]["numbers"] if n is not None}
                    for f in focus:
                        a, b = parse_range(f, where)
                        missing = [n for n in range(a, b + 1) if n not in shown]
                        if missing:
                            raise DeckError(f"{where}: focus {f} has lines that are not shown: {missing}")
                    item["focus"] = focus
                if part.get("image"):
                    if not part.get("alt"):
                        raise DeckError(f"{where}: an image needs alt")
                    item["image"], item["alt"] = part["image"], part["alt"]
                if part.get("caption"):
                    item["caption"] = part["caption"]
                built[label].append(item)
        out["turns"].append(built)
    return out


def render(data):
    template = TEMPLATE.read_text(encoding="utf-8")
    a = template.index(START)
    b = template.index(END)
    # "<" as < keeps a "</script>" in the code from closing the data block.
    payload = json.dumps(data, ensure_ascii=False, indent=1).replace("<", "\\u003c")
    block = (f"{START} build.py writes this block. Change nothing outside it. ===== -->\n"
             f'<script type="application/json" id="deck">\n{payload}\n</script>\n')
    return template[:a] + block + template[b:]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", required=True, type=Path, help="the project folder that the file paths start from")
    ap.add_argument("decks", nargs="+", type=Path)
    args = ap.parse_args()
    failed = 0
    for deck_path in args.decks:
        try:
            data = resolve(json.loads(deck_path.read_text(encoding="utf-8")), args.root.resolve())
        except (DeckError, json.JSONDecodeError) as e:
            print(f"FAIL {deck_path}: {e}", file=sys.stderr)
            failed += 1
            continue
        out = deck_path.with_suffix(".html")
        out.write_text(render(data), encoding="utf-8")
        slides = 2 + 3 * len(data["turns"])
        print(f"ok   {out} ({len(data['turns'])} turns, {slides} slides)")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
