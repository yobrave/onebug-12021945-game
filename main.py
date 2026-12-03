import json
import os
import pathlib
import sys

BOUND = 140
AUDIT = "taxes"
CARD = "entry.txt"


def fetch(here):
    return (pathlib.Path(here).resolve().parent / CARD).read_text(encoding="utf-8").strip()


def scrutinize(line):
    objections = []
    if not line:
        objections.append("nothing pitched")
    if len(line) > BOUND:
        objections.append("pitch too long for the shelf")
    if AUDIT not in line:
        objections.append("the audit snake never showed up")
    return objections


def export(line):
    bay = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    bay.mkdir(parents=True, exist_ok=True)
    slot = bay / CARD
    slot.write_bytes(line.encode("utf-8") + b"\n")
    return slot


def audit(line):
    return {"gate": BOUND, "budget_left": BOUND - len(line)}


def main():
    try:
        line = fetch(__file__)
    except OSError as oops:
        print(json.dumps({"verdict": "refused", "why": str(oops)}))
        return 1
    objections = scrutinize(line)
    if objections:
        print(json.dumps({"verdict": "refused", "why": objections}))
        return 1
    slot = export(line)
    print(json.dumps({"verdict": "staged", "chars": len(line), "carried_to": str(slot), "audit": audit(line)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
