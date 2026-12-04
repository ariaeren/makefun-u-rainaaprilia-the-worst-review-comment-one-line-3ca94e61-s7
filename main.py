#!/usr/bin/env python3
"""Write the one-line review comment to entry.txt (deterministic, gate: 1-160 chars)."""
import os

LINE = "4th 'fix', 3rd rollback: the bug is your direct dependency now; prod installed you both."


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
