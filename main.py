# moon comeback wiring r47 — dispatch table
import hashlib
import json
import os
from pathlib import Path

SKY_CAP = 240

ACTIONS = {}


def action(name):
    def wrap(fn):
        ACTIONS[name] = fn
        return fn
    return wrap


@action("fetch")
def fetch(box):
    return (box / "entry.txt").read_text(encoding="utf-8")


@action("check")
def check(line):
    if len(line) > SKY_CAP:
        raise SystemExit("moon line too long")
    return line


@action("polish")
def polish(line):
    if line != line.strip():
        raise SystemExit("moon dust on the edges")
    return line


@action("publish")
def publish(line):
    yard = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "yard")
    yard.mkdir(parents=True, exist_ok=True)
    (yard / "entry.txt").write_text(line, encoding="utf-8")
    return {"stamp": hashlib.sha1(line.encode("utf-8")).hexdigest()[:10], "chars": len(line), "yard": str(yard)}


if __name__ == "__main__":
    home = Path(__file__).resolve().parent
    line = ACTIONS["check"](ACTIONS["fetch"](home))
    print(json.dumps(ACTIONS["publish"](line), ensure_ascii=True))
