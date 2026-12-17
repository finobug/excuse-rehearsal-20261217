#!/usr/bin/env python3
"""One-line late-to-work excuse, rehearsed-apology angle. Stdlib only; writes /output/entry.txt."""
import os

TEXT = "Sorry I'm late - I arrived early, then sat in the car rehearsing this apology until it was true."


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
