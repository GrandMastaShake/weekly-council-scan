# The runoff

From the week's big stories and loudest stock moves to the names several causal steps away, each chain written
out hop by hop before any of it was scored (Pass 36 B). Each link carries the direction the session expected;
the numbers are the link's return over its benchmark (SPY for S&P 500 names, IWM for the rest) from the first
open after the map was committed, signed by that expectation. `lab/forward_runoff.py` regenerates this page;
edits by hand are overwritten.

Maps scored: 40. Waiting on their window: 5. Not scored (invalid, uncommitted or edited after entry): 0.

| Group | 5 sessions: mean (t) | links / triggers | 20 sessions: mean (t) | links / triggers |
|---|---|---|---|---|
| **Two or more steps out (decisive)** | -0.43% (-0.80) | 134 / 40 | +1.33% (+0.96) | 67 / 19 |
| One step (the obvious name) | -3.68% (-1.15) | 10 / 10 | -1.08% (-0.22) | 6 / 6 |
| Two steps | -1.15% (-1.59) | 74 / 37 | +0.03% (+0.02) | 36 / 18 |
| Three or four steps | +0.38% (+0.41) | 60 / 33 | +2.79% (+0.89) | 31 / 18 |
| Two or more steps, story triggers | -0.19% (-0.30) | 113 / 30 | +0.78% (+0.49) | 60 / 15 |
| Two or more steps, stock triggers | -1.14% (-1.13) | 21 / 10 | +3.37% (+1.23) | 7 / 4 |
| Two or more steps, expected to outperform (buys) | -1.17% (-1.44) | 66 / 31 | -1.73% (-1.17) | 36 / 16 |
| Two or more steps, expected to underperform (avoids) | +0.81% (+1.10) | 68 / 35 | +4.63% (+2.03) | 31 / 17 |
| Two or more steps, outside the S&P 500 | -0.30% (-0.53) | 126 / 40 | +1.18% (+0.67) | 62 / 19 |
| Two or more steps, S&P 500 names | -1.74% (-0.47) | 8 / 6 | +3.29% (+8.51) | 5 / 3 |
| Two or more steps, no run-up before entry | +0.41% (+0.73) | 101 / 37 | +4.31% (+1.85) | 51 / 18 |
| Two or more steps, already run 3% its way | -2.37% (-1.71) | 33 / 19 | -3.22% (-0.85) | 16 / 9 |

Means are over triggers (each trigger is the mean of its links); t is over triggers.

**Did they actually fall?** Links two or more steps out, each link counted once, on their own return and not
over a benchmark. Shown, not part of the registered reading. The benchmark columns are the same days.

| Expected to | Sessions | Links (names) | Fell | Fell 5% or more | Middle return | Mean return | Trailed the benchmark | Benchmark fell | Benchmark mean |
|---|---|---|---|---|---|---|---|---|---|
| underperform (avoids) | 5 | 68 (58) | 36 of 68 (53%) | 19 of 68 (28%) | -0.40% | -0.63% | 36 of 68 (53%) | 27 of 68 (40%) | +0.10% |
| underperform (avoids) | 20 | 31 (31) | 17 of 31 (55%) | 14 of 31 (45%) | -4.18% | -3.06% | 18 of 31 (58%) | 17 of 31 (55%) | -1.59% |
| outperform (buys) | 5 | 66 (56) | 46 of 66 (70%) | 17 of 66 (26%) | -2.44% | -2.29% | 44 of 66 (67%) | 40 of 66 (61%) | -0.69% |
| outperform (buys) | 20 | 36 (34) | 23 of 36 (64%) | 18 of 36 (50%) | -5.35% | -3.14% | 21 of 36 (58%) | 25 of 36 (69%) | -2.62% |

No price found, so not counted anywhere on this page: HZO, LEG, LP, PCH, RMAX, SCVL, THS. A company bought out can drop out
this way, usually after a jump, which would count against an avoid.

| Trigger | Day | Entry | Sessions from the story | Links (steps) | Signed, 5 sessions | Signed, 20 sessions |
|---|---|---|---|---|---|---|
| defensives-staples-utilities-breakout | 2026-11-13 | 2026-11-17 | 2 | TLN (1), LEU (2), CENX (2), MIR (3), MSEX (2) | +1.60% | +4.93% |
| hot-cpi-december-hike | 2026-11-13 | 2026-11-17 | 2 | LPLA (2), PCTY (2), CACC (2), GO (3), EZPW (3) | -2.93% | -3.45% |
| iran-tension-tankers-hit | 2026-11-13 | 2026-11-17 | 2 | INSW (2), KTOS (2), VG (3), LXU (3) | -7.27% | -4.80% |
| nvidia-ceo-huang-resigns | 2026-11-13 | 2026-11-17 | 2 | AMD (1), MRVL (2), TER (2), CRWV (2), SANM (3), APLD (3) | -0.78% | +6.19% |
| ten-year-yield-crosses-five | 2026-11-13 | 2026-11-17 | 2 | ORC (2), BOH (2), STC (3), FND (3), FG (3) | -3.05% | -4.76% |
| TSN up | 2026-11-16 | 2026-11-23 | 5 | PPC (1), TXRH (2), ELAN (3) | -1.78% | +1.59% |
| WSM down | 2026-11-19 | 2026-11-23 | 2 | ARHS (1), LEG (2), HOFT (2) | +1.04% | +14.01% |
| fear-came-back-vix-doubles | 2026-11-20 | 2026-11-23 | 1 | VIRT (2), TW (2), FHI (2), EVR (2), CG (3) | -1.00% | -1.12% |
| fed-december-hike-factories-slow | 2026-11-20 | 2026-11-23 | 1 | SNEX (2), KMT (2), TBI (2), ARCB (3), FIVE (2) | +0.15% | +0.14% |
| medicare-audits-hit-insurers | 2026-11-20 | 2026-11-23 | 1 | ALHC (1), AGL (2), EHTH (3) | +1.02% | +1.51% |
| nvidia-beat-then-probe-reports | 2026-11-20 | 2026-11-23 | 1 | FCN (2), SMCI (2), STRL (3), MOD (3), HPQ (3) | +3.93% | -9.48% |
| plain-beat-fancy-staples-hold | 2026-11-20 | 2026-11-23 | 1 | SENEA (2), NWN (2), SLGN (3), MBUU (3) | -0.43% | -3.66% |
| HPE up | 2026-11-23 | 2026-11-30 | 4 | SANM (2), AAOI (3) | -1.97% | -0.94% |
| ADI down | 2026-11-24 | 2026-11-30 | 3 | VSH (1), ACLS (3), COHU (3) | -3.98% | -2.10% |
| houthi-strikes-saudi-refineries | 2026-11-27 | 2026-11-30 | 1 | PBF (3), STNG (2), JBLU (3) | -0.08% | +7.58% |
| junk-spreads-widen-in-rally | 2026-11-27 | 2026-11-30 | 1 | JEF (2), PJT (3), FCN (3) | -1.65% | -3.98% |
| nvidia-rehires-huang-credit-watch | 2026-11-27 | 2026-11-30 | 1 | AMKR (2), CRDO (3), MOD (3), ACMR (3) | -2.90% | +9.52% |
| retail-beats-rewarded-chip-beats-sold | 2026-11-27 | 2026-11-30 | 1 | YETI (2), AVT (2), KLIC (3) | +0.39% | -2.37% |
| strong-economy-hot-core-fed-hike | 2026-11-27 | 2026-11-30 | 1 | IBKR (2), UPST (2), LGIH (4) | +2.68% | +5.97% |
| BIIB up | 2026-12-03 | 2026-12-07 | 2 | AZN (1), CABA (2), KYTX (2) | -3.70% | -- |
| DXCM down | 2026-12-03 | 2026-12-07 | 2 | SENS (1), AHCO (2) | -12.92% | -- |
| ai-encryption-scare-bitcoin-gold | 2026-12-04 | 2026-12-07 | 1 | LAES (2), RMBS (2), CLSK (3), CDE (3) | +2.53% | -- |
| cyber-monday-record-empty-aisles | 2026-12-04 | 2026-12-07 | 1 | PACK (2), GXO (2), MAC (2) | -0.19% | -- |
| jobs-fell-surveys-strong-yields-5 | 2026-12-04 | 2026-12-07 | 1 | KFRC (2), MSM (2), STC (3) | +0.75% | -- |
| nvidia-late-filing-control-weakness | 2026-12-04 | 2026-12-07 | 1 | WK (2), DFIN (2), FCN (2), SMCI (2) | +0.46% | -- |
| openai-revenue-miss-ai-bills | 2026-12-04 | 2026-12-07 | 1 | CRWV (1), APLD (3), OWL (2), POWL (3) | +8.48% | -- |
| TSLA down | 2026-12-07 | 2026-12-14 | 5 | FLY (2), RDW (2) | -1.38% | -- |
| APP up | 2026-12-08 | 2026-12-14 | 4 | U (2), APPS (2), PLTK (3) | +4.64% | -- |
| ai-data-center-pause-who-pays | 2026-12-11 | 2026-12-14 | 1 | BE (2), IESC (3), MOD (3), CRDO (3) | -0.65% | -- |
| bonds-smell-slowdown-home-sales-fall | 2026-12-11 | 2026-12-14 | 1 | RMAX (2), STC (2), ETD (3), NNN (2) | +0.59% | -- |
| fed-hiked-promised-more | 2026-12-11 | 2026-12-14 | 1 | LGIH (2), RKT (2), TREE (3), EZPW (3) | +2.54% | -- |
| oil-war-premium-came-out | 2026-12-11 | 2026-12-14 | 1 | ULCC (2), ARKO (2), INSW (2), SND (3) | -6.43% | -- |
| tesla-ends-spacex-merger-talks | 2026-12-11 | 2026-12-14 | 1 | SATS (2), RKLB (2), LUNR (2) | -7.33% | -- |
| JBL up | 2026-12-16 | 2026-12-21 | 3 | FLEX (1), BELFB (2), MOD (3), NVT (3) | -3.00% | -- |
| LEN down | 2026-12-17 | 2026-12-21 | 2 | MRP (2), FOR (3), JELD (3), LP (3) | +1.69% | -- |
| fed-not-done-yields-near-five | 2026-12-18 | 2026-12-21 | 1 | RKT (3), HZO (3), RUN (3), LPLA (3) | +0.15% | -- |
| housing-starts-permits-fall | 2026-12-18 | 2026-12-21 | 1 | IBP (2), PCH (3), STC (3), AMH (3), CVCO (2) | +1.98% | -- |
| nike-low-brands-lose-shoppers | 2026-12-18 | 2026-12-21 | 1 | SCVL (2), BURL (3), DECK (2), THS (3) | -2.62% | -- |
| oil-war-premium-came-back | 2026-12-18 | 2026-12-21 | 1 | INSW (2), JBLU (2), ARKO (2), LXU (3) | +3.55% | -- |
| oracle-funds-ai-buildout | 2026-12-18 | 2026-12-21 | 1 | POWL (3), STRL (3), AAON (3), LEU (4), CENX (3) | -4.10% | -- |

The registered reading waits for 60 scored links two or more steps out, from at least 20 triggers, on the
20-session number: confirmed at +1.0% or more with t of 2 or more; rejected at zero or below with 100 links.
Before that this page shows direction, not proof.
