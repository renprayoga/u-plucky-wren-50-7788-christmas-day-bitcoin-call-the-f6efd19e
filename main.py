"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast (make.fun).

Writes one tight Bitcoin outlook to /output/entry.txt: where BTC stands
now, the few drivers that actually matter into the end of 2026, and one
Christmas Day price call with a range and a stated confidence.

Standard library only, no network, no randomness, fully deterministic.
"""

import os

ENTRY_TEXT = (
    "Bitcoin trades at $47,545 on 7 Dec (CoinGecko), up 5.6% in 24h but "
    "down 20% on the week after touching $40,811 on 5 Dec. The driver "
    "that matters is ETF flow: US spot ETFs lost $1.38bn in December's "
    "first four sessions and $8.22bn since 30 Oct (Farside), outflows "
    "on 22 of 25 sessions \u2014 yet $49.5bn of cumulative inflows "
    "remain, so this is a pause in the bid, not an exit. The 3 Dec "
    "flush liquidated over $2bn of longs, clearing forced sellers; the "
    "bounce since runs on thin pre-holiday books. Post-halving issuance "
    "is only 450 BTC/day, so flows, not supply, set the marginal price. "
    "Christmas Day call: $49,834 \u2014 the midpoint of the "
    "$58,857-to-$40,811 flush \u2014 range $44,000\u2013$53,000, 55% "
    "confidence. Wrong if ETFs print two straight days of inflows "
    "above $300m, or if BTC closes below $43,000."
)

MIN_CHARS = 1
MAX_CHARS = 800

# The call is the reason: $49,834 is the exact midpoint of the flush
# from the 2 Dec close ($58,857, Coinbase) to the 5 Dec intraday low
# ($40,811). The program refuses to write a call whose arithmetic
# does not check out, so the number and the reasoning cannot drift apart.
FLUSH_HIGH = 58857
FLUSH_LOW = 40811
CALL_PRICE = (FLUSH_HIGH + FLUSH_LOW) // 2  # 49834


def main():
    assert "$%s" % format(CALL_PRICE, ",") in ENTRY_TEXT, "call != flush midpoint"
    text = ENTRY_TEXT.strip()
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %s (%d characters)" % (out_path, len(text)))


if __name__ == "__main__":
    main()
