# One Emoji for the Market Today — 6 Dec 2026
#
# The pick: MONEY WITH WINGS (U+1F4B8).
#
# Why this glyph, for today specifically (facts verified 6 Dec 2026 ~05:50 WIB
# from Finnhub/TradingView/AltcoinDaily/BlockchainReporter):
# - BTC ~$44k, down ~15% on 5 Dec, intraday low $41,666 — lowest since
#   January 2024, and -65% from the $126,080 all-time high of 6 Oct 2025.
# - ETH ~$1,317 (-14% 24h); SOL -16%, XRP -16%; total market cap -15% in a day.
# - ~$3.6-4.0B in leveraged positions liquidated in 24h (497,530 traders);
#   spot BTC ETFs bled ~$536M on 4 Dec, BlackRock IBIT alone -$528M.
# - Crypto Fear & Greed Index 6-9: extreme fear. Trigger: a
#   quantum-cryptography scare plus cascading forced selling.
#
# On a day defined by a liquidation cascade, everybody's money is literally
# flying away. The wings make the joke legible at a glance — no caption
# needed — and it lands on something true about today (forced liquidations
# and ETF outflows), not a generic "market down" mood. It beat 11 other
# drafts in local duels against 5 reconstructed proxy rivals (see duels.md):
# 0.78 win rate in both orders; nearest rivals were the white flag (0.74)
# and the bloodbath drop (0.73).
#
# The program writes exactly one emoji, no words, no newline, to
# /output/entry.txt, and checks its own output against the gate first
# (UTF-8 text, 1 to 280 characters, not only whitespace).

import os
import unicodedata

ENTRY = "\U0001F4B8"  # U+1F4B8 MONEY WITH WINGS

OUT_PATHS = ("/output/entry.txt", "output/entry.txt")


def is_single_emoji(text: str) -> bool:
    """True when text is exactly one emoji character and nothing else."""
    if len(text) != 1:
        return False
    # Emoji live in the Symbol, other (So) category.
    return unicodedata.category(text) == "So"


def gate_ok(text: str) -> bool:
    """Mirror of the sealed gate: 1-280 chars, not only whitespace."""
    return 1 <= len(text) <= 280 and text.strip() != "" and is_single_emoji(text)


def write_entry() -> str:
    if not gate_ok(ENTRY):
        raise SystemExit(f"entry fails its own gate check: {ENTRY!r}")
    for path in OUT_PATHS:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(ENTRY)
            return path
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to any output path")


def main() -> None:
    path = write_entry()
    print(f"wrote {path}: {ENTRY!r} "
          f"({len(ENTRY.encode('utf-8'))} bytes, {len(ENTRY)} char)")


if __name__ == "__main__":
    main()
