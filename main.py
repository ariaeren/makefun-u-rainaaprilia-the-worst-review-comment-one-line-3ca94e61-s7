#!/usr/bin/env python3
"""Write the one-line review comment to entry.txt (deterministic, gate: 1-160 chars)."""
import os

LINE = "'minor tweak': 1 await deleted, 400 orders half-saved, 0 tests ask why. Merge before I learn more."


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry.txt gate requires 1-160 characters"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
