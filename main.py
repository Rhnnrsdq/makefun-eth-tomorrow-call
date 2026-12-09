#!/usr/bin/env python3
"""Writes a one-to-two sentence ETH price call to /output/entry.txt."""

import sys

LINE = (
    "ETH closes tomorrow near $1,560, riding today's 5% bounce as $1.6B of "
    "Friday options notional gets pinned to the $1,550 max-pain strike. The "
    "call is proven wrong if ETH prints below $1,450."
)


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
