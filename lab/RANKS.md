# Desk ranks

Each desk's ranked ten with a probability of beating SPY, written before Monday's open and scored after
Friday's close (Pass 34 B). `lab/forward_ranks.py` regenerates this page each Monday; edits by hand are
overwritten. Nothing reads the ranks but this scorer.

Scored weeks: 5. Waiting on their close: 1. Late or edited after the open (not scored): 0.

## Model: claude-fable-5-2 (4 weeks)

| Desk | Weeks | Mean rank IC (t) | Brier | Brier skill | Mean p | Beat SPY | Ranks 1-5 | Ranks 6-10 | 1-5 minus 6-10 (t) | Engine names | Added names |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Cecil | 4 | -0.06 (-0.20) | 0.247 | +0.01 | 51% | 57% | -0.01% | -0.09% | +0.07% (+0.09) | -0.38% | +0.09% |
| Marky | 4 | -0.02 (-0.14) | 0.246 | +0.02 | 51% | 65% | +0.08% | -0.30% | +0.38% (+0.35) | -0.16% | -0.09% |
| Ophelia | 4 | -0.10 (-0.40) | 0.246 | +0.02 | 51% | 75% | +1.16% | +0.86% | +0.30% (+0.41) | +1.44% | +0.83% |
| pooled | 4 | -0.05 (-0.40) | 0.246 | +0.01 | 51% | 66% | +0.41% | +0.16% | +0.25% (+0.64) | +0.30% | +0.28% |

Calibration, all desks:

| p | Names | Mean p | Beat SPY |
|---|---|---|---|
| 45-54 | 119 | 51% | 66% |
| 55-64 | 1 | 55% | 100% |

| Week | SPY | Cecil IC / skill / 1-5 minus 6-10 | Marky IC / skill / 1-5 minus 6-10 | Ophelia IC / skill / 1-5 minus 6-10 |
|---|---|---|---|---|
| 2026-11-23 | +0.55% | +0.65 / +0.09 / +1.68% | -0.19 / +0.06 / -0.64% | -0.02 / +0.07 / +0.51% |
| 2026-11-30 | -0.51% | -0.71 / -0.03 / -1.60% | -0.10 / -0.00 / -2.13% | -0.04 / +0.02 / +0.96% |
| 2026-12-07 | -2.70% | -0.43 / -0.02 / -0.91% | -0.08 / -0.02 / +1.46% | +0.42 / +0.01 / +1.52% |
| 2026-12-21 | +1.22% | +0.25 / +0.01 / +1.12% | +0.31 / +0.02 / +2.83% | -0.75 / -0.03 / -1.80% |

## Model: claude-sonnet-5-5 (1 weeks)

| Desk | Weeks | Mean rank IC (t) | Brier | Brier skill | Mean p | Beat SPY | Ranks 1-5 | Ranks 6-10 | 1-5 minus 6-10 (t) | Engine names | Added names |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Cecil | 1 | +0.50 (--) | 0.252 | -0.01 | 50% | 0% | -3.38% | -5.53% | +2.15% (--) | -4.48% | -4.45% |
| Marky | 1 | -0.14 (--) | 0.258 | -0.03 | 50% | 20% | -1.68% | -1.75% | +0.07% (--) | -3.34% | -1.02% |
| Ophelia | 1 | +0.07 (--) | 0.244 | +0.02 | 50% | 50% | +2.21% | -2.93% | +5.14% (--) | +3.02% | -1.81% |
| pooled | 1 | +0.08 (--) | 0.251 | -0.00 | 50% | 23% | -0.95% | -3.40% | +2.45% (--) | -1.60% | -2.43% |

Calibration, all desks:

| p | Names | Mean p | Beat SPY |
|---|---|---|---|
| 45-54 | 28 | 50% | 25% |
| 55-64 | 2 | 55% | 0% |

| Week | SPY | Cecil IC / skill / 1-5 minus 6-10 | Marky IC / skill / 1-5 minus 6-10 | Ophelia IC / skill / 1-5 minus 6-10 |
|---|---|---|---|---|
| 2026-12-14 | +3.14% | +0.50 / -0.01 / +2.15% | -0.14 / -0.03 / +0.07% | +0.07 / +0.02 / +5.14% |

The registered reading waits for 40 scored weeks: a desk shows ranking skill if its mean IC has t >= 1.64 and its
Brier skill is above zero; four rows are four looks, so a lone pass needs t >= 2.24. Before that this page shows
direction, not proof.
