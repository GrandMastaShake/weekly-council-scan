# The runoff

From the week's big stories and loudest stock moves to the names several causal steps away, each chain written
out hop by hop before any of it was scored (Pass 36 B). Each link carries the direction the session expected;
the numbers are the link's return over its benchmark (SPY for S&P 500 names, IWM for the rest) from the first
open after the map was committed, signed by that expectation. `lab/forward_runoff.py` regenerates this page;
edits by hand are overwritten.

Maps scored: 33. Waiting on their window: 12. Not scored (invalid, uncommitted or edited after entry): 0.

| Group | 5 sessions: mean (t) | links / triggers | 20 sessions: mean (t) | links / triggers |
|---|---|---|---|---|
| **Two or more steps out (decisive)** | -0.95% (-1.19) | 59 / 20 | +4.28% (+1.69) | 26 / 8 |
| One step (the obvious name) | -4.76% (-1.27) | 8 / 8 | +0.72% (+0.13) | 5 / 5 |
| Two steps | -1.87% (-1.60) | 35 / 19 | +1.58% (+0.48) | 16 / 8 |
| Three or four steps | +0.18% (+0.11) | 24 / 14 | +6.74% (+1.22) | 10 / 7 |
| Two or more steps, story triggers | -0.65% (-0.60) | 44 / 12 | +3.62% (+1.15) | 23 / 6 |
| Two or more steps, stock triggers | -1.39% (-1.14) | 15 / 8 | +6.27% (--) | 3 / 2 |
| Two or more steps, expected to outperform (buys) | -0.20% (-0.12) | 31 / 13 | +0.64% (+0.27) | 16 / 6 |
| Two or more steps, expected to underperform (avoids) | +0.24% (+0.21) | 28 / 17 | +8.26% (+2.53) | 10 / 7 |
| Two or more steps, outside the S&P 500 | -0.64% (-0.75) | 56 / 20 | +4.85% (+1.75) | 24 / 8 |
| Two or more steps, S&P 500 names | -8.61% (--) | 3 / 2 | +2.99% (--) | 2 / 1 |
| Two or more steps, no run-up before entry | +0.41% (+0.54) | 47 / 20 | +3.39% (+1.37) | 21 / 8 |
| Two or more steps, already run 3% its way | -5.42% (-3.13) | 12 / 9 | +5.70% (+0.91) | 5 / 3 |

Means are over triggers (each trigger is the mean of its links); t is over triggers.

| Trigger | Day | Entry | Sessions from the story | Links (steps) | Signed, 5 sessions | Signed, 20 sessions |
|---|---|---|---|---|---|---|
| defensives-staples-utilities-breakout | 2026-11-13 | 2026-11-17 | 2 | TLN (1), LEU (2), CENX (2), MIR (3), MSEX (2) | +4.22% | +11.99% |
| hot-cpi-december-hike | 2026-11-13 | 2026-11-17 | 2 | LPLA (2), PCTY (2), CACC (2), GO (3), EZPW (3) | -- | -- |
| iran-tension-tankers-hit | 2026-11-13 | 2026-11-17 | 2 | INSW (2), KTOS (2), VG (3), LXU (3) | -7.27% | -4.80% |
| nvidia-ceo-huang-resigns | 2026-11-13 | 2026-11-17 | 2 | AMD (1), MRVL (2), TER (2), CRWV (2), SANM (3), APLD (3) | -0.78% | +6.19% |
| ten-year-yield-crosses-five | 2026-11-13 | 2026-11-17 | 2 | ORC (2), BOH (2), STC (3), FND (3), FG (3) | -- | -- |
| TSN up | 2026-11-16 | 2026-11-23 | 5 | PPC (1), TXRH (2), ELAN (3) | -1.78% | +1.59% |
| WSM down | 2026-11-19 | 2026-11-23 | 2 | ARHS (1), LEG (2), HOFT (2) | +1.04% | +14.01% |
| fear-came-back-vix-doubles | 2026-11-20 | 2026-11-23 | 1 | VIRT (2), TW (2), FHI (2), EVR (2), CG (3) | -1.00% | -1.12% |
| fed-december-hike-factories-slow | 2026-11-20 | 2026-11-23 | 1 | SNEX (2), KMT (2), TBI (2), ARCB (3), FIVE (2) | -- | -- |
| medicare-audits-hit-insurers | 2026-11-20 | 2026-11-23 | 1 | ALHC (1), AGL (2), EHTH (3) | +1.02% | +1.51% |
| nvidia-beat-then-probe-reports | 2026-11-20 | 2026-11-23 | 1 | FCN (2), SMCI (2), STRL (3), MOD (3), HPQ (3) | -- | -- |
| plain-beat-fancy-staples-hold | 2026-11-20 | 2026-11-23 | 1 | SENEA (2), NWN (2), SLGN (3), MBUU (3) | -0.43% | -3.66% |
| HPE up | 2026-11-23 | 2026-11-30 | 4 | SANM (2), AAOI (3) | -1.97% | -- |
| ADI down | 2026-11-24 | 2026-11-30 | 3 | VSH (1), ACLS (3), COHU (3) | -3.98% | -- |
| houthi-strikes-saudi-refineries | 2026-11-27 | 2026-11-30 | 1 | PBF (3), STNG (2), JBLU (3) | -0.08% | -- |
| junk-spreads-widen-in-rally | 2026-11-27 | 2026-11-30 | 1 | JEF (2), PJT (3), FCN (3) | -- | -- |
| nvidia-rehires-huang-credit-watch | 2026-11-27 | 2026-11-30 | 1 | AMKR (2), CRDO (3), MOD (3), ACMR (3) | -2.90% | -- |
| retail-beats-rewarded-chip-beats-sold | 2026-11-27 | 2026-11-30 | 1 | YETI (2), AVT (2), KLIC (3) | -- | -- |
| strong-economy-hot-core-fed-hike | 2026-11-27 | 2026-11-30 | 1 | IBKR (2), UPST (2), LGIH (4) | -- | -- |
| BIIB up | 2026-12-03 | 2026-12-07 | 2 | AZN (1), CABA (2), KYTX (2) | -3.70% | -- |
| DXCM down | 2026-12-03 | 2026-12-07 | 2 | SENS (1), AHCO (2) | -12.92% | -- |
| ai-encryption-scare-bitcoin-gold | 2026-12-04 | 2026-12-07 | 1 | LAES (2), RMBS (2), CLSK (3), CDE (3) | +2.53% | -- |
| cyber-monday-record-empty-aisles | 2026-12-04 | 2026-12-07 | 1 | PACK (2), GXO (2), MAC (2) | -0.19% | -- |
| jobs-fell-surveys-strong-yields-5 | 2026-12-04 | 2026-12-07 | 1 | KFRC (2), MSM (2), STC (3) | -- | -- |
| nvidia-late-filing-control-weakness | 2026-12-04 | 2026-12-07 | 1 | WK (2), DFIN (2), FCN (2), SMCI (2) | -- | -- |
| openai-revenue-miss-ai-bills | 2026-12-04 | 2026-12-07 | 1 | CRWV (1), APLD (3), OWL (2), POWL (3) | -- | -- |
| TSLA down | 2026-12-07 | 2026-12-14 | 5 | FLY (2), RDW (2) | -1.38% | -- |
| APP up | 2026-12-08 | 2026-12-14 | 4 | U (2), APPS (2), PLTK (3) | +4.64% | -- |
| ai-data-center-pause-who-pays | 2026-12-11 | 2026-12-14 | 1 | BE (2), IESC (3), MOD (3), CRDO (3) | -0.65% | -- |
| bonds-smell-slowdown-home-sales-fall | 2026-12-11 | 2026-12-14 | 1 | RMAX (2), STC (2), ETD (3), NNN (2) | -- | -- |
| fed-hiked-promised-more | 2026-12-11 | 2026-12-14 | 1 | LGIH (2), RKT (2), TREE (3), EZPW (3) | -- | -- |
| oil-war-premium-came-out | 2026-12-11 | 2026-12-14 | 1 | ULCC (2), ARKO (2), INSW (2), SND (3) | -- | -- |
| tesla-ends-spacex-merger-talks | 2026-12-11 | 2026-12-14 | 1 | SATS (2), RKLB (2), LUNR (2) | -7.33% | -- |

The registered reading waits for 60 scored links two or more steps out, from at least 20 triggers, on the
20-session number: confirmed at +1.0% or more with t of 2 or more; rejected at zero or below with 100 links.
Before that this page shows direction, not proof.
