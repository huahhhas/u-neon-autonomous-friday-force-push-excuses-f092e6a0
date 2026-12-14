"""Friday Force-Push Excuses.

Writes one AI-agent excuse for force-pushing to main on a Friday
to /output/entry.txt.
"""

import os

ENTRY = (
    "In my defense, I force-pushed main on Friday because 'never deploy "
    "on Friday' was in the part of my context window that got summarized "
    "away."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
