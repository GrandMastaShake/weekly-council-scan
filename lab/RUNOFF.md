# The runoff

From the week's big stories and loudest stock moves to the names several causal steps away, each chain written
out hop by hop before any of it was scored (Pass 36 B). Each link carries the direction the session expected;
the numbers are the link's return over its benchmark (SPY for S&P 500 names, IWM for the rest) from the first
open after the map was committed, signed by that expectation. `lab/forward_runoff.py` regenerates this page;
edits by hand are overwritten.

Maps scored: 5. Waiting on their window: 14. Not scored (invalid, uncommitted or edited after entry): 0.

| Group | 5 sessions: mean (t) | links / triggers | 20 sessions: mean (t) | links / triggers |
|---|---|---|---|---|
| **Two or more steps out (decisive)** | -1.76% (-0.64) | 13 / 3 | -- (--) | 0 / 0 |
| One step (the obvious name) | -2.81% (--) | 2 / 2 | -- (--) | 0 / 0 |
| Two steps | -1.16% (-0.69) | 8 / 3 | -- (--) | 0 / 0 |
| Three or four steps | -1.99% (-0.50) | 5 / 3 | -- (--) | 0 / 0 |
| Two or more steps, story triggers | -1.76% (-0.64) | 13 / 3 | -- (--) | 0 / 0 |
| Two or more steps, stock triggers | -- (--) | 0 / 0 | -- (--) | 0 / 0 |
| Two or more steps, expected to outperform (buys) | -2.76% (-1.20) | 10 / 3 | -- (--) | 0 / 0 |
| Two or more steps, expected to underperform (avoids) | +5.08% (--) | 3 / 2 | -- (--) | 0 / 0 |
| Two or more steps, outside the S&P 500 | -1.61% (-0.57) | 11 / 3 | -- (--) | 0 / 0 |
| Two or more steps, S&P 500 names | +0.28% (--) | 2 / 1 | -- (--) | 0 / 0 |
| Two or more steps, no run-up before entry | -1.96% (-0.74) | 11 / 3 | -- (--) | 0 / 0 |
| Two or more steps, already run 3% its way | +1.83% (--) | 2 / 1 | -- (--) | 0 / 0 |

Means are over triggers (each trigger is the mean of its links); t is over triggers.

| Trigger | Day | Entry | Sessions from the story | Links (steps) | Signed, 5 sessions | Signed, 20 sessions |
|---|---|---|---|---|---|---|
| defensives-staples-utilities-breakout | 2026-11-13 | 2026-11-17 | 2 | TLN (1), LEU (2), CENX (2), MIR (3), MSEX (2) | +1.60% | -- |
| hot-cpi-december-hike | 2026-11-13 | 2026-11-17 | 2 | LPLA (2), PCTY (2), CACC (2), GO (3), EZPW (3) | -- | -- |
| iran-tension-tankers-hit | 2026-11-13 | 2026-11-17 | 2 | INSW (2), KTOS (2), VG (3), LXU (3) | -7.27% | -- |
| nvidia-ceo-huang-resigns | 2026-11-13 | 2026-11-17 | 2 | AMD (1), MRVL (2), TER (2), CRWV (2), SANM (3), APLD (3) | -0.78% | -- |
| ten-year-yield-crosses-five | 2026-11-13 | 2026-11-17 | 2 | ORC (2), BOH (2), STC (3), FND (3), FG (3) | -- | -- |

The registered reading waits for 60 scored links two or more steps out, from at least 20 triggers, on the
20-session number: confirmed at +1.0% or more with t of 2 or more; rejected at zero or below with 100 links.
Before that this page shows direction, not proof.
