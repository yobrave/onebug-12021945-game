import json
import os
from pathlib import Path


def build():
    root = Path(__file__).resolve().parent

    def read():
        return " ".join((root / "entry.txt").read_text(encoding="utf-8").split())

    def spill(text):
        spot = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
        spot.mkdir(parents=True, exist_ok=True)
        (spot / "entry.txt").write_bytes((text + "\n").encode("utf-8"))

    return read, spill


def main():
    read, spill = build()
    line = read()
    if not line:
        raise SystemExit("nothing to stage")
    spill(line)
    stats = {
        name: fn(line)
        for name, fn in (
            ("chars", len),
            ("tokens", lambda t: len(t.split())),
        )
    }
    stats["verdict"] = "staged" if line else "missing"
    print(json.dumps(stats))


if __name__ == "__main__":
    main()
