#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — make.fun bounty entry.

Writes one forecast text (at most 300 characters, two sentences) to
/output/entry.txt: a specific SOL/USD price for tomorrow Dec 5, 2026,
plus the reasoning behind that number and what would prove it wrong.

The forecast text below is the winner of a 16-variant pairwise
tournament (judged by Groq + Cohere; GLM did not run — OpenRouter
credits exhausted, 402 on all 32 calls), chosen against the bounty
judge's five criteria in order: concrete prediction + thesis +
invalidation; one definite number; a real driver; a checkable
invalidation price; and clear, 1-2 sentences. Champion: v07,
3 wins / 1 draw / 0 losses, Buchholz 10.0.

Evidence path to the number $69.05 (market data, 4 Dec 2026 ~16:55 WIB):
  - SOL ~$66.73 (Finnhub/Binance 09:49 UTC) after the Dec 3 crash from
    $71.53 to a $62.35 low; 7-day range $64.45-$73.65, midpoint $69.05.
  - The crash liquidated $2.64B across crypto after the NSA's 2 Dec
    post-quantum warning; BTC fell to ~$50,730.
  - US nonfarm payrolls land tonight, 4 Dec 21:30 WIB (consensus
    ~86-90k vs 165k prior); a soft print cuts Fed-hike odds ahead of
    the Dec 9 meeting and squeezes shorts.
  - $69.05 is the 7-day midpoint; $71.14 is the next resistance.
  - Wrong if $65 breaks (the Nov 21 low).

Deterministic: no input, no clock, no randomness — the same bytes on
every run.
"""

import os

ENTRY = (
    "SOL $69.05 tomorrow Dec 5. A soft NFP sparks a short squeeze "
    "after $2.64B in liquidations, and SOL reclaims its 7-day "
    "midpoint of $69.05 on the way to $71.14. Wrong if $65 breaks."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
