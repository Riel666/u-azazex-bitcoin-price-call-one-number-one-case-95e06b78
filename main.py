#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case (make.fun).

Writes one 280-character forecast to /output/entry.txt: a specific BTC/USD
price for 21:00 WIB (14:00 UTC) on 5 December 2026 plus the reasoning behind
it. Standard library only, no network, deterministic: the same bytes are
written on every run.

Call, verified against live sources on 4 Dec 2026 ~10:30 WIB: Binance
BTC/USDT $52,250, -12.1% in 24h, day range $50,855-$59,457, prior close
$59,422 (Finnhub); daily RSI 17.4, extremely oversold, after a crash to a
28-month low near $51,000 on NSA quantum-encryption warnings (TradingView);
buyers hold the $51,000-$52,000 zone and near-term resistance is $55,100
(Bitrue). Base case is a relief bounce toward $55,100; $54,900 sits just
under it. A daily close below $49,500 invalidates the bounce and opens
$44,000.
"""

import os

ENTRY = ("BTC/USD $54,900 at 21:00 WIB, 5 Dec 2026. After a 12% washout to "
         "$50,855, RSI 17.4 is extremely oversold and buyers hold "
         "$51,000-$52,000. Relief bounce toward $55,100 resistance; $54,900 "
         "sits just under it. Invalidation: a daily close below $49,500 "
         "opens $44,000.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"entry length {len(text)} outside 1..280")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    dst = os.path.join(out_dir, "entry.txt")
    with open(dst, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The gate reads exactly the bytes written: refuse a partial write.
    if os.path.getsize(dst) != len(text.encode("utf-8")):
        raise SystemExit("entry.txt write incomplete")
    print(f"wrote {len(text)} chars to {dst}")


if __name__ == "__main__":
    main()
