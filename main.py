#!/usr/bin/env python3
"""One-line excuse for being late: the rehearsed apology paradox.

Writes the 96-character line to entry.txt. Standard library only.
"""
import os

LINE = (
    "Sorry I'm late - I arrived early, then sat in the car "
    "rehearsing this apology until it was true."
)


def main() -> None:
    assert 0 < len(LINE) <= 140
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
