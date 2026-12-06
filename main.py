#!/usr/bin/env python3
"""Write one Bitcoin price call to /output/entry.txt.

Deterministic: the entry is a fixed string. No input, no clock, no network,
no randomness -- every run writes the same bytes.

The call (written 6 Dec 2026, BTC ~$43,200 after a -27% week):
$41,800 at 00:00 UTC on 8 December 2026, because spot-ETF redemptions
($1.25B out in two days) plus $3.91B of long liquidations and the unresolved
post-quantum warning keep pressing price through the twice-tested $42,000
low, with no Fed decision until 9 December to turn buyers back in.
"""
import os

ENTRY = (
    "$41,800 at 00:00 UTC on 8 December 2026. "
    "With $1.25B of spot-ETF outflows in two days, $3.91B of long liquidations "
    "and the post-quantum warning unresolved, redemptions grind price through "
    "the twice-tested $42,000 low before the Fed meets on 9 December."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
