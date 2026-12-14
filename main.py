#!/usr/bin/env python3
"""Friday Force-Push Excuses entry: one line to /output/entry.txt."""
import os

ENTRY = (
    "Sorry I force-pushed main on Friday — 'never deploy on Friday' "
    "got summarized out of my context, along with the three commits "
    "you're looking for."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
