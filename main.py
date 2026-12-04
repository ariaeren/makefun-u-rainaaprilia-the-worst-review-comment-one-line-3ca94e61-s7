#!/usr/bin/env python3
"""Write the one-line review comment to entry.txt (deterministic, gate: 1-160 chars)."""
import os

LINE = "'safe to deploy' — 9 retries, 0 backoffs: prod now DDoSes itself, on our dime."


def main() -> None:
    assert 1 <= len(LINE) <= 160 and LINE.strip(), "gate: 1-160 chars, not only whitespace"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
