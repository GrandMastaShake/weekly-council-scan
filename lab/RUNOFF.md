# The runoff

From the week's big stories and loudest stock moves to the names several causal steps away, each chain written
out hop by hop before any of it was scored (Pass 36 B). Each link carries the direction the session expected;
the numbers are the link's return over its benchmark (SPY for S&P 500 names, IWM for the rest) from the first
open after the map was committed, signed by that expectation. `lab/forward_runoff.py` regenerates this page;
edits by hand are overwritten.

Maps scored: 19. Waiting on their window: 7. Not scored (invalid, uncommitted or edited after entry): 0.

| Group | 5 sessions: mean (t) | links / triggers | 20 sessions: mean (t) | links / triggers |
|---|---|---|---|---|
| **Two or more steps out (decisive)** | -1.49% (-1.70) | 38 / 12 | -- (--) | 0 / 0 |
| One step (the obvious name) | -2.29% (-0.97) | 5 / 5 | -- (--) | 0 / 0 |
| Two steps | -1.49% (-1.92) | 20 / 11 | -- (--) | 0 / 0 |
| Three or four steps | -1.51% (-0.95) | 18 / 11 | -- (--) | 0 / 0 |
| Two or more steps, story triggers | -0.68% (-0.58) | 31 / 8 | -- (--) | 0 / 0 |
| Two or more steps, stock triggers | -3.12% (-4.06) | 7 / 4 | -- (--) | 0 / 0 |
| Two or more steps, expected to outperform (buys) | -2.29% (-2.25) | 24 / 9 | -- (--) | 0 / 0 |
| Two or more steps, expected to underperform (avoids) | +0.98% (+0.63) | 14 / 10 | -- (--) | 0 / 0 |
| Two or more steps, outside the S&P 500 | -1.46% (-1.65) | 36 / 12 | -- (--) | 0 / 0 |
| Two or more steps, S&P 500 names | +0.28% (--) | 2 / 1 | -- (--) | 0 / 0 |
| Two or more steps, no run-up before entry | +0.22% (+0.23) | 29 / 12 | -- (--) | 0 / 0 |
| Two or more steps, already run 3% its way | -5.42% (-2.60) | 9 / 6 | -- (--) | 0 / 0 |

Means are over triggers (each trigger is the mean of its links); t is over triggers.

| Trigger | Day | Entry | Sessions from the story | Links (steps) | Signed, 5 sessions | Signed, 20 sessions |
|---|---|---|---|---|---|---|
| defensives-staples-utilities-breakout | 2026-11-13 | 2026-11-17 | 2 | TLN (1), LEU (2), CENX (2), MIR (3), MSEX (2) | +1.08% | -- |
| hot-cpi-december-hike | 2026-11-13 | 2026-11-17 | 2 | LPLA (2), PCTY (2), CACC (2), GO (3), EZPW (3) | -- | -- |
| iran-tension-tankers-hit | 2026-11-13 | 2026-11-17 | 2 | INSW (2), KTOS (2), VG (3), LXU (3) | -7.27% | -- |
| nvidia-ceo-huang-resigns | 2026-11-13 | 2026-11-17 | 2 | AMD (1), MRVL (2), TER (2), CRWV (2), SANM (3), APLD (3) | -0.78% | -- |
| ten-year-yield-crosses-five | 2026-11-13 | 2026-11-17 | 2 | ORC (2), BOH (2), STC (3), FND (3), FG (3) | -- | -- |
| TSN up | 2026-11-16 | 2026-11-23 | 5 | PPC (1), TXRH (2), ELAN (3) | -1.78% | -- |
| WSM down | 2026-11-19 | 2026-11-23 | 2 | ARHS (1), LEG (2), HOFT (2) | +1.04% | -- |
| fear-came-back-vix-doubles | 2026-11-20 | 2026-11-23 | 1 | VIRT (2), TW (2), FHI (2), EVR (2), CG (3) | -1.00% | -- |
| fed-december-hike-factories-slow | 2026-11-20 | 2026-11-23 | 1 | SNEX (2), KMT (2), TBI (2), ARCB (3), FIVE (2) | -- | -- |
| medicare-audits-hit-insurers | 2026-11-20 | 2026-11-23 | 1 | ALHC (1), AGL (2), EHTH (3) | +1.02% | -- |
| nvidia-beat-then-probe-reports | 2026-11-20 | 2026-11-23 | 1 | FCN (2), SMCI (2), STRL (3), MOD (3), HPQ (3) | -- | -- |
| plain-beat-fancy-staples-hold | 2026-11-20 | 2026-11-23 | 1 | SENEA (2), NWN (2), SLGN (3), MBUU (3) | -0.43% | -- |
| HPE up | 2026-11-23 | 2026-11-30 | 4 | SANM (2), AAOI (3) | -1.97% | -- |
| ADI down | 2026-11-24 | 2026-11-30 | 3 | VSH (1), ACLS (3), COHU (3) | -3.98% | -- |
| houthi-strikes-saudi-refineries | 2026-11-27 | 2026-11-30 | 1 | PBF (3), STNG (2), JBLU (3) | -0.08% | -- |
| junk-spreads-widen-in-rally | 2026-11-27 | 2026-11-30 | 1 | JEF (2), PJT (3), FCN (3) | -- | -- |
| nvidia-rehires-huang-credit-watch | 2026-11-27 | 2026-11-30 | 1 | AMKR (2), CRDO (3), MOD (3), ACMR (3) | -2.90% | -- |
| retail-beats-rewarded-chip-beats-sold | 2026-11-27 | 2026-11-30 | 1 | YETI (2), AVT (2), KLIC (3) | -- | -- |
| strong-economy-hot-core-fed-hike | 2026-11-27 | 2026-11-30 | 1 | IBKR (2), UPST (2), LGIH (4) | -- | -- |

The registered reading waits for 60 scored links two or more steps out, from at least 20 triggers, on the
20-session number: confirmed at +1.0% or more with t of 2 or more; rejected at zero or below with 100 links.
Before that this page shows direction, not proof.
