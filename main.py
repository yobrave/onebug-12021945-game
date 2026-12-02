import sys
from pathlib import Path

PITCH = (
    "SNOOZE — horror game: your alarm clock gains one extra second of "
    "consciousness every morning. By day 30 it remembers what you did."
)


def emit(path: Path) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = PITCH.strip()
    assert payload, "pitch must not be blank"
    path.write_text(payload, encoding="utf-8")
    return len(payload)


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    raise SystemExit(0 if emit(target) > 0 else 1)
