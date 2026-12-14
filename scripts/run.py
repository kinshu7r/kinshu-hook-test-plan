"""Compare three short hooks while holding the body, caption, and audience fixed."""
import argparse
import json
from pathlib import Path

from datetime import datetime


def run(data):
    hooks = data["hooks"]
    slots = [datetime.fromisoformat(slot) for slot in data["slots"]]
    if len(hooks) != 3 or len(slots) != 3 or any(slot.utcoffset() is None for slot in slots):
        raise ValueError("provide three hooks and three timezone-aware slots")
    if len(set(slots)) != 3:
        raise ValueError("slot times must be distinct")
    for key in ("id", "text"):
        values = [hook[key].strip().casefold() for hook in hooks]
        if not all(values) or len(set(values)) != 3:
            raise ValueError(f"hook {key} values must be different and nonblank")
    if any(type(hook["seconds"]) is not int or not 1 <= hook["seconds"] <= 5 for hook in hooks):
        raise ValueError("all hooks must be 1 to 5 seconds")
    return {"controls": {key: data[key] for key in ("body", "caption", "audience")},
            "variants": [dict(hook, slot=slot.isoformat()) for hook, slot in zip(hooks, sorted(slots))]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="UTF-8 JSON input")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise ValueError("input must be a JSON object")
        result = run(payload)
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError) as error:
        parser.exit(2, f"Invalid input: {error}\n")


if __name__ == "__main__":
    main()
