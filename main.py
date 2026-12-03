#!/usr/bin/env python3
"""Write the one-line review comment to entry.txt (deterministic, gate: 1-160 chars)."""
import os

LINE = "3rd 'fix', 4th rollback: the bug lists you as a dependency; prod runs you both."


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
