# Forward record

Every design registered in the Testing Room, scored on Council weeks that closed
after it was registered -- weeks it could not have been tuned on. `lab/forward.py`
regenerates this page each Monday (scheduled task 8); edits by hand are overwritten.
Scoring is the lab's: Monday open to Friday close, dividend-adjusted, cash earns zero.

Last run: 2026-12-21 12:10. Forward weeks: 13 (2026-09-21, 2026-09-28, 2026-10-05, 2026-10-12, 2026-10-19, 2026-10-26, 2026-11-02, 2026-11-09, 2026-11-16, 2026-11-23, 2026-11-30, 2026-12-07, 2026-12-14).

| Design | Source | Weeks | Alpha / wk | At exposure | Invested | vs production | Better / differed | vs random | Cumulative | Max DD |
|---|---|---|---|---|---|---|---|---|---|---|
| **Real Council** (official book) | engines + LLM layer | 13 | +0.21% | +0.07% | 79% | +0.24% | 7/13 | -- | -8.2% | -9.4% |
| production | engines as live | 13 | -0.03% | -0.07% | 96% | -- | -- | -0.55% (41%) | -11.2% | -12.1% |
| no-screen | Pass 3, H3 | 13 | -0.16% | -0.17% | 98% | -0.12% | 2/3 | -0.69% (40%) | -12.6% | -13.5% |
| O-last | Pass 3, H2 | 13 | +0.13% | +0.11% | 98% | +0.17% | 6/12 | -0.41% (42%) | -9.3% | -11.8% |
| M-skip | Pass 3, H1 | 13 | +0.25% | +0.23% | 97% | +0.29% | 9/13 | -0.28% (44%) | -7.7% | -8.8% |
| O-last+M-skip | Pass 3 | 13 | +0.38% | +0.36% | 98% | +0.41% | 7/13 | -0.17% (46%) | -6.2% | -10.3% |
| O-rs | Pass 2 | 13 | -0.07% | -0.07% | 97% | -0.03% | 6/12 | -0.59% (39%) | -11.7% | -13.1% |
| O-rs+ | Pass 2 | 13 | +0.26% | +0.25% | 98% | +0.30% | 7/13 | -0.28% (43%) | -7.9% | -12.7% |
| M-15 | Pass 2 | 13 | +0.05% | +0.02% | 96% | +0.08% | 3/4 | -0.46% (43%) | -10.2% | -11.3% |
| M-0 | Pass 2 | 13 | +0.61% | +0.59% | 97% | +0.65% | 7/10 | +0.09% (52%) | -3.3% | -8.1% |
| O-rs+M-15 | Pass 2 | 13 | -0.18% | -0.20% | 96% | -0.15% | 5/12 | -0.70% (39%) | -13.0% | -13.0% |
| no-Ophelia | Pass 2, reference | 13 | +0.17% | +0.12% | 93% | +0.21% | 5/13 | -0.38% (43%) | -8.9% | -12.5% |
| Ophelia-solo | Pass 9b, the engine alone | 12 | +0.60% | +0.60% | 100% | +0.53% | 10/12 | -0.07% (59%) | -6.2% | -16.8% |
| Ophelia-solo-ownmap | Pass 10, the owner's map (weekly clusters) | 12 | +1.05% | +1.05% | 100% | +0.99% | 7/12 | +0.38% (50%) | +0.6% | -6.5% |
| Cecil-solo | Pass 11, the engine alone with a point-in-time P/E | 12 | +1.02% | +1.02% | 100% | +0.95% | 6/12 | +0.35% (51%) | -0.1% | -11.6% |
| Union-equal | Pass 13, every engine's five, equal over the union | 12 | +0.51% | +0.51% | 100% | +0.44% | 9/12 | -0.20% (50%) | -5.8% | -7.7% |
| channel-universe | Pass 49, the engines scan only the channel screen's names | 4 | +0.21% | +0.20% | 95% | +1.06% | 3/4 | +0.10% (56%) | +1.1% | -4.6% |

## By week (book return)

| Week | SPY | Real Council | production | no-screen | O-last | M-skip | O-last+M-skip | O-rs | O-rs+ | M-15 | M-0 | O-rs+M-15 | no-Ophelia | Ophelia-solo | Ophelia-solo-ownmap | Cecil-solo | Union-equal | channel-universe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-09-21 | +0.67% | +0.41% | -0.56% | -0.56% | +0.74% | -0.95% | +0.56% | -3.23% | -3.21% | -0.56% | -0.56% | -3.97% | -2.28% | -- | -- | -- | -- | -- |
| 2026-09-28 | +0.17% | -1.15% | -3.49% | -3.49% | -2.81% | -3.04% | -2.29% | -2.53% | -2.26% | -3.49% | +0.33% | -2.50% | -2.56% | -2.89% | -3.04% | -2.26% | -2.27% | -- |
| 2026-10-05 | +1.15% | -1.36% | +1.66% | +1.66% | +0.68% | +0.75% | +0.63% | +1.53% | +5.31% | +1.65% | +1.16% | +1.49% | +1.29% | +4.19% | +0.32% | +3.19% | +2.13% | -- |
| 2026-10-12 | -1.99% | -5.16% | -3.03% | -3.03% | +0.49% | -2.68% | +1.05% | -0.66% | -0.86% | -3.03% | -2.88% | -0.44% | +2.52% | -16.84% | -3.86% | +5.07% | -4.60% | -- |
| 2026-10-19 | -0.95% | +2.08% | +0.76% | +0.76% | +1.01% | +2.24% | +2.73% | +2.71% | +2.50% | +0.79% | -0.02% | +2.46% | +1.18% | +2.37% | +1.04% | +1.23% | +2.01% | -- |
| 2026-10-26 | -0.86% | +1.25% | +0.87% | +1.15% | -0.14% | +1.55% | +0.16% | -0.69% | -0.34% | +0.88% | +0.63% | -0.64% | +0.39% | +1.77% | +2.05% | +0.87% | +0.72% | -- |
| 2026-11-02 | -3.18% | +0.51% | +1.02% | -0.72% | +0.99% | +0.20% | +0.16% | +2.18% | +1.89% | +0.95% | +0.86% | -0.01% | +0.66% | +1.99% | +3.24% | +0.57% | +0.57% | -- |
| 2026-11-09 | +1.67% | +0.91% | +0.58% | +0.48% | +1.94% | +1.18% | +1.57% | +2.50% | +2.52% | +1.03% | +0.78% | +3.07% | +2.74% | -1.08% | -0.45% | +3.02% | +1.48% | -- |
| 2026-11-16 | -7.98% | -2.85% | -6.14% | -6.13% | -6.81% | -4.37% | -5.18% | -7.38% | -7.39% | -5.88% | -4.93% | -6.88% | -6.97% | -2.68% | -3.27% | -6.81% | -5.70% | -- |
| 2026-11-23 | +0.55% | +2.47% | +3.15% | +3.08% | +3.13% | +2.43% | +2.48% | +3.50% | +3.77% | +3.05% | +3.64% | +3.46% | +3.42% | +3.45% | +2.41% | +3.37% | +3.54% | +3.38% |
| 2026-11-30 | -0.51% | -2.14% | -1.01% | -1.02% | -0.79% | -0.29% | -0.10% | -1.28% | -1.28% | -0.96% | -0.25% | -1.30% | -1.51% | +0.11% | -1.22% | -1.09% | -0.85% | +1.93% |
| 2026-12-07 | -2.70% | -4.04% | -6.14% | -6.10% | -7.11% | -5.82% | -6.90% | -6.49% | -6.50% | -5.92% | -5.82% | -6.50% | -7.61% | -0.89% | -2.26% | -7.18% | -4.47% | -4.59% |
| 2026-12-14 | +3.14% | +0.94% | +1.08% | +1.07% | -0.41% | +1.29% | -0.80% | -1.83% | -1.54% | +1.28% | +4.20% | -1.47% | +0.17% | +6.16% | +6.16% | +0.75% | +2.02% | +0.59% |

A five-name weekly book moves about 1.7 points a week against SPY, so a design needs
roughly 40 forward weeks before its mean says much (lab/README.md, "What nine weeks
can and cannot say"). Read this page for direction and for designs that break, not
for proof. "production" is today's engine code replayed, so it follows every
change to production; the Real Council row is what was actually booked.

"At exposure" is the book's return less its invested share of SPY's: cash earns
zero, so a book half in cash is held to half of SPY's week. "Better / differed"
counts the weeks a design beat production out of the weeks its names differed
from production's; a week with the same names is a tie, not a loss.
