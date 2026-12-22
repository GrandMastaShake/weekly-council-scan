# Idle money: the cash sleeve and the stops' proceeds, in SPY

The official book beside the same book with its idle money in SPY, scored after each week closes (lab Pass 71, Read B).
Lab only: no book changes, no desk reads this, and it is not advice. `lab/forward_idle.py` rewrites this page from
the closed weeks in `portfolio/history/` and SPY's daily bars; there is no ledger, and edits by hand are overwritten.

Last run: 2026-12-21 22:13. Scored weeks, from the week of 2026-12-28: **0**.

Nothing is read before 40 scored weeks. Until then the numbers below show direction, not proof.

## The three lines

| Line | Weeks | Cumulative | Largest drawdown | Mean week against SPY | Beat SPY when it rose | Beat SPY when it fell |
|---|---|---|---|---|---|---|
| As booked | 0 | +0.00% | +0.00% | -- | 0 of 0 | 0 of 0 |
| Cash in SPY | 0 | +0.00% | +0.00% | -- | 0 of 0 | 0 of 0 |
| Cash and stops in SPY | 0 | +0.00% | +0.00% | -- | 0 of 0 | 0 of 0 |
| SPY | 0 | +0.00% | +0.00% | | | |

Cash earns zero in the first line. The second puts the week's cash share in SPY for the week. The third also puts
what a fired stop left into SPY, from the close of the day it fired to the week's last close.

## The registered read: the sleeve's timing

| Weeks | Mean cash share | Its standard deviation | Mean of T per week | Newey-West t | Status |
|---|---|---|---|---|---|
| 0 | -- | -- | -- | -- | too early (0 of 40 scored weeks) |

T is (the mean cash share less the week's) times SPY's week: what the changing sleeve earned over a sleeve of the same
average size that never changed. The sleeve times the market at a mean above zero with a t of 2 or more; a sleeve
that moved by less than one point cannot be read.

## Shown, not judged

- The sleeve itself: cash in SPY less as booked is -- cumulative. Its sign is the market's.
- The Council's own stops: none fired in the scored weeks.
