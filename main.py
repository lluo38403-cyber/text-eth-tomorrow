"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: one short forecast: price call + thesis + invalidation level. Basis: ETH $1,330.85 and BTC $42,939 (CoinGecko, 2026-12-06 01:12 UTC). BTC broke the $43,000 shelf, ETH is falling faster than BTC, next bid near $1,280; reclaim of $1,390 invalidates the call.
"""

import os

ENTRY = 'ETH $1,290 tomorrow: Bitcoin just lost the $43,000 shelf and ETH is falling faster than BTC, with the next real bid near $1,280; wrong if ETH reclaims $1,390.'

assert ENTRY.strip() and "\n" not in ENTRY
assert ENTRY == ENTRY.strip()


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
