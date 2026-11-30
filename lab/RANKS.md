# Desk ranks

Each desk's ranked ten with a probability of beating SPY, written before Monday's open and scored after
Friday's close (Pass 34 B). `lab/forward_ranks.py` regenerates this page each Monday; edits by hand are
overwritten. Nothing reads the ranks but this scorer.

Scored weeks: 1. Waiting on their close: 1. Late or edited after the open (not scored): 0.

## Model: claude-fable-5-2 (1 weeks)

| Desk | Weeks | Mean rank IC (t) | Brier | Brier skill | Mean p | Beat SPY | Ranks 1-5 | Ranks 6-10 | 1-5 minus 6-10 (t) | Engine names | Added names |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Cecil | 1 | +0.65 (--) | 0.229 | +0.09 | 52% | 90% | +3.02% | +1.34% | +1.68% (--) | +2.04% | +2.24% |
| Marky | 1 | -0.19 (--) | 0.234 | +0.06 | 52% | 100% | +2.65% | +3.30% | -0.64% (--) | +3.24% | +2.86% |
| Ophelia | 1 | -0.02 (--) | 0.232 | +0.07 | 52% | 90% | +2.73% | +2.21% | +0.51% (--) | +1.52% | +2.88% |
| pooled | 1 | +0.12 (--) | 0.232 | +0.07 | 52% | 93% | +2.80% | +2.28% | +0.52% (--) | +2.27% | +2.66% |

Calibration, all desks:

| p | Names | Mean p | Beat SPY |
|---|---|---|---|
| 45-54 | 29 | 52% | 93% |
| 55-64 | 1 | 55% | 100% |

| Week | SPY | Cecil IC / skill / 1-5 minus 6-10 | Marky IC / skill / 1-5 minus 6-10 | Ophelia IC / skill / 1-5 minus 6-10 |
|---|---|---|---|---|
| 2026-11-23 | +0.55% | +0.65 / +0.09 / +1.68% | -0.19 / +0.06 / -0.64% | -0.02 / +0.07 / +0.51% |

The registered reading waits for 40 scored weeks: a desk shows ranking skill if its mean IC has t >= 1.64 and its
Brier skill is above zero; four rows are four looks, so a lone pass needs t >= 2.24. Before that this page shows
direction, not proof.
