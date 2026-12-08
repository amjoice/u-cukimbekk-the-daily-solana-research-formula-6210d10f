"""Daily Solana Research Formula — make.fun entry.

Writes the formula text to /output/entry.txt. Standard library only;
no network, no dependencies. The text is the entry: a practical,
ordered AI workflow for automating daily Solana market research and
alerting, built to be put into production with minimal rework.
"""

import os

ENTRY = (
    "06:00/12:00/18:00/00:00 UTC cron: 1) Helius: whale txs >$100k, holder "
    "deltas; Birdeye: SOL price, top-100 volume; DexScreener: new pairs, "
    "liquidity; LunarCrush: sentiment. 2) Score: vol +300% vs 7d median (2), "
    "\u00b18%/1h (1), holders +5%/day (1), whale inflow (2); liq <$50k = risk "
    "flag; \u22654 = signal, \u22656 + whale = URGENT. 3) GPT-4o 3-line brief per signal + "
    "Solscan link \u2192 Postgres. 4) Telegram: URGENT instantly, else 18:00 UTC "
    "digest; dedup (token+signal) 12h, max 8/day, /mute. 5) Retry 3x backoff, "
    "respect 429s; stale feed >15min pages on-call, pauses alerts; $5/day cap; "
    "SQLite cache."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
