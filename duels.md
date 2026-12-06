# Local duels — One Emoji for the Market Today (6 Dec 2026)

## Method

- Judge brief: the published brief in `competition.yaml` (deadpan market-watcher;
  criteria in order: single emoji about the market today, funniest, sharpest/true
  about today, legible at a glance, picked for today not any day; shock value
  does not count). Scoring per house rule: each call gives the picked entry
  0.5 + margin/10 (margin 1-5), the other entry the rest; a game is the mean
  of its two calls (one in each order).
- Judge here: the builder applying the published brief (the house judge is
  z-ai/glm-5.3-flash via OpenRouter — NOT available locally, so these are
  simulated duels, not house verdicts; treat the rates as estimates).
- Blind rounds: no live artifacts exist. The 5 proxy rivals are the most
  obvious entries other entrants would plausibly submit, reconstructed from
  the brief: 📉 chart decreasing, 😱 screaming in fear, 💀 skull,
  🚨 police-car light (alarm), 🔻 red triangle down.
- Bar (per standing order): win rate ≥ 0.75 in BOTH orders.

## Market facts grounding every draft (verified 6 Dec 2026 ~05:50 WIB)

BTC ~$44k (-15% 5 Dec, low $41,666, lowest since Jan 2024, -65% from ATH
$126,080); ETH ~$1,317 (-14%); $3.6-4B liquidated in 24h (497,530 traders);
Fear & Greed 6-9; trigger: quantum-cryptography scare + ETF outflows
(IBIT -$528M on 4 Dec).

## Results — per-call shares (order 1 = draft first, order 2 = draft second)

| Draft | Meaning | vs 📉 | vs 😱 | vs 💀 | vs 🚨 | vs 🔻 | Order 1 | Order 2 | Mean | Bar? |
|---|---|---|---|---|---|---|---|---|---|---|
| 💸 | money flying away (liquidations) | W3/W3 | W2/W3 | W2/W1 | W3/W3 | W4/W4 | 0.78 | 0.78 | **0.78** | ✅ YES |
| 🏳️ | white flag (capitulation) | W3/W2 | W2/W2 | W1/W1 | W3/W3 | W4/W3 | 0.76 | 0.72 | 0.74 | ❌ (ord 2) |
| 🩸 | bloodbath | W2/W2 | W2/W1 | W1/W2 | W3/W3 | W3/W4 | 0.72 | 0.74 | 0.73 | ❌ |
| 🫠 | melting face (portfolio melting) | W2/W2 | W2/W1 | W1/L1 | W2/W3 | W3/W3 | 0.70 | 0.66 | 0.68 | ❌ |
| 🪦 | headstone (RIP market) | W2/W2 | W1/W2 | L1/W1 | W2/W2 | W3/W3 | 0.64 | 0.70 | 0.67 | ❌ |
| 🧻 | paper hands | W2/W2 | W1/W2 | L1/L1 | W2/W2 | W3/W3 | 0.64 | 0.66 | 0.65 | ❌ |
| 🐻 | bear market | W2/W2 | W1/W1 | L1/L1 | W2/W2 | W3/W3 | 0.64 | 0.64 | 0.64 | ❌ |
| 🥶 | freezing (crypto winter) | W2/W2 | W1/W1 | L1/L1 | W2/W2 | W3/W2 | 0.64 | 0.62 | 0.63 | ❌ |
| ⚰️ | coffin | W2/W1 | W1/W1 | L1/L1 | W2/W2 | W3/W3 | 0.64 | 0.62 | 0.63 | ❌ |
| 😭 | crying (lost everything) | W1/W1 | L1/L1 | L2/L1 | W1/W1 | W2/W2 | 0.52 | 0.54 | 0.53 | ❌ |
| ⏪ | rewind (back to Jan 2024 prices) | L1/L2 | L1/L1 | L2/L1 | W1/L1 | W1/W1 | 0.46 | 0.42 | 0.44 | ❌ |
| 🕳️ | hole (fell into a hole) | L1/L1 | L2/L1 | L2/L2 | W1/L1 | W1/W1 | 0.44 | 0.42 | 0.43 | ❌ |

Wn = draft wins that call at margin n; Ln = draft loses at margin n.
Per-call share: win at margin m → 0.5 + m/10; loss at margin m → 0.5 − m/10.
Order columns are the mean share across the 5 proxies in that order.

## Head-to-head among the top 3 (both orders)

- 💸 vs 🏳️: 💸 wins margin 1 both orders — money flying away is funnier at a
  glance; the capitulation flag needs one extra inference step.
- 💸 vs 🩸: 💸 wins margin 1 both orders — liquidations are the day's sharpest
  true story; bloodbath is the generic word for any crash day.
- 🏳️ vs 🩸: 🏳️ wins margin 1 both orders — capitulation is more specific to
  today than bloodbath.

## Decision

**Best draft: 💸 (U+1F4B8 MONEY WITH WINGS) — 0.78 / 0.78, clears the 0.75 bar
in both orders in local simulation.** Honest caveat: the local judge is the
builder, not the house model, and proxies are reconstructed, not live
artifacts — the real final depends on the actual field and the house judge.
No draft was faked past the bar: 🏳️ (0.76/0.72) and 🩸 (0.72/0.74) are
reported as below bar.
