# Desk ranks

Each desk's ranked ten with a probability of beating SPY, written before Monday's open and scored after
Friday's close (Pass 34 B). `lab/forward_ranks.py` regenerates this page each Monday; edits by hand are
overwritten. Nothing reads the ranks but this scorer.

Scored weeks: 2. Waiting on their close: 1. Late or edited after the open (not scored): 0.

## Model: claude-fable-5-2 (2 weeks)

| Desk | Weeks | Mean rank IC (t) | Brier | Brier skill | Mean p | Beat SPY | Ranks 1-5 | Ranks 6-10 | 1-5 minus 6-10 (t) | Engine names | Added names |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Cecil | 2 | -0.03 (--) | 0.243 | +0.03 | 51% | 70% | +1.14% | +1.10% | +0.04% (--) | +0.15% | +1.54% |
| Marky | 2 | -0.14 (--) | 0.242 | +0.03 | 52% | 79% | +0.26% | +1.57% | -1.31% (--) | +0.83% | +0.89% |
| Ophelia | 2 | -0.03 (--) | 0.239 | +0.04 | 51% | 80% | +1.74% | +1.00% | +0.73% (--) | +1.07% | +1.50% |
| pooled | 2 | -0.09 (--) | 0.241 | +0.03 | 51% | 76% | +1.05% | +1.24% | -0.19% (--) | +0.68% | +1.33% |

Calibration, all desks:

| p | Names | Mean p | Beat SPY |
|---|---|---|---|
| 45-54 | 58 | 51% | 76% |
| 55-64 | 1 | 55% | 100% |

| Week | SPY | Cecil IC / skill / 1-5 minus 6-10 | Marky IC / skill / 1-5 minus 6-10 | Ophelia IC / skill / 1-5 minus 6-10 |
|---|---|---|---|---|
| 2026-11-23 | +0.55% | +0.65 / +0.09 / +1.68% | -0.19 / +0.06 / -0.64% | -0.02 / +0.07 / +0.51% |
| 2026-11-30 | -0.51% | -0.71 / -0.03 / -1.60% | -0.10 / -0.00 / -1.98% | -0.04 / +0.02 / +0.96% |

The registered reading waits for 40 scored weeks: a desk shows ranking skill if its mean IC has t >= 1.64 and its
Brier skill is above zero; four rows are four looks, so a lone pass needs t >= 2.24. Before that this page shows
direction, not proof.
