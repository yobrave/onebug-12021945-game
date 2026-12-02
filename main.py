import json
import os
import pathlib

BOUND = 140


def count_solid(text):
    total = 0
    for ch in text:
        if ch.isprintable() and not ch.isspace():
            total += 1
    return total


def dispatch():
    den = pathlib.Path(__file__).resolve().parent
    line = (den / "entry.txt").read_text(encoding="utf-8").strip()
    solid = count_solid(line)
    healthy = 1 <= len(line) <= BOUND and solid > 0
    shelf = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    shelf.mkdir(parents=True, exist_ok=True)
    (shelf / "entry.txt").write_text(line, encoding="utf-8", newline="\n")
    print(json.dumps({
        "health": "good" if healthy else "bad",
        "span": len(line),
        "solid": solid,
        "recipe": "game-pitch-r60",
        "mode": BOUND,
    }))
    return 0


raise SystemExit(dispatch())
