#!/usr/bin/env python3
"""Two Drops Left: The Passive-Aggressive Coffee Machine Note

Two drops: exactly how much coffee optimism can hold.
"""
import os

TEXT = 'Whoever left two drops: thank you, I now know exactly how much coffee my optimism can hold. The pot is by the sink, where dreams go.'
assert len(TEXT) + 1 <= 180


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-26 afternoon: re-ran locally, output verified.
