#!/usr/bin/env python3
"""Write the single review-comment line for the judge gate (1-160 UTF-8 chars)."""
import os

LINE = (
    "Third 'fix' this sprint, fourth rollback: the bug now lists you "
    "as a direct dependency, and prod has installed you both."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
