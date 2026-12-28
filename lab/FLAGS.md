# Four flags on every booked pick

Facts known before Monday's open, written beside each booked position and scored after Friday's close (lab Pass 68).
Lab only: no book changes, no desk reads this, and it is not advice. `lab/forward_flags.py` regenerates this page from
`lab/flags_ledger.json`, which is append-only; edits by hand are overwritten.

Last run: 2026-12-28 12:21. Prices through 2026-12-28. Weeks logged: 4; scored: **3**; waiting on their close: 1; late (not scored): 0.

Nothing is read before 40 scored weeks. Until then the numbers below show direction, not proof.

## The four registered reads

| Flag | On | Flagged / unflagged positions | Split weeks | Mean weekly difference | Newey-West t | Status |
|---|---|---|---|---|---|---|
| up more than 5% the week before | the Council's positions | 4 / 11 | 3 | +1.83% | +1.03 | too early (3 of 40 scored weeks) |
| under its 200-day average | all positions | 13 / 39 | 3 | +1.05% | +0.42 | too early (3 of 40 scored weeks) |
| 20% of its book or more | all positions | 4 / 51 | 3 | -1.34% | -1.47 | too early (3 of 40 scored weeks) |
| reported in the ten days before | all positions | 0 / 55 | 0 | -- | -- | too early (3 of 40 scored weeks) |

The difference is the flagged positions' mean return over SPY less the unflagged ones', Monday's open to Friday's close, in weeks
where both exist. A flag holds at t of -2.24 or lower (+2.24 or higher for the earnings flag) with at least 15 split weeks.

## Every flag on every pool (shown, not judged)

| Flag | On | Flagged / unflagged | Split weeks | Mean weekly difference | t |
|---|---|---|---|---|---|
| up more than 5% the week before | the Arena's positions | 11 / 29 | 3 | -2.93% | -3.06 |
| up more than 5% the week before | all positions | 15 / 40 | 3 | -1.44% | -3.88 |
| under its 200-day average | the Council's positions | 2 / 13 | 2 | -1.03% | -- |
| under its 200-day average | the Arena's positions | 11 / 26 | 3 | +0.46% | +0.18 |
| 20% of its book or more | the Council's positions | 4 / 11 | 3 | -1.10% | -1.71 |
| 20% of its book or more | the Arena's positions | 0 / 40 | 0 | -- | -- |
| reported in the ten days before | the Council's positions | 0 / 15 | 0 | -- | -- |
| reported in the ten days before | the Arena's positions | 0 / 40 | 0 | -- | -- |

## The Council book's market exposure (shown, not judged)

Scored Council weeks: 3. Mean logged beta of the book: +0.48.

| | Weeks | Book less SPY, per week |
|---|---|---|
| Weeks SPY rose | 2 | -0.84% |
| Weeks SPY fell | 1 | -1.34% |
| Book less its beta times SPY | 3 | -1.18% (t -1.56) |

The book here is names and booked weights with no stops and cash at zero; it is not the Tracker's official return.

## The Council's book for the week of 2026-12-28

| Name | Weight | Week before | Against its 200-day | Beta | Last report | Flags up |
|---|---|---|---|---|---|---|
| RBLX | 21.7% | +8.6% | +53.8% | +1.49 | -- | jumped, heavy |
| ALL | 20.2% | +4.9% | +11.2% | +0.01 | -- | heavy |
| HCA | 18.1% | +6.6% | +17.7% | +0.20 | -- | jumped |
| CSCO | 12.3% | +6.4% | +25.5% | +1.48 | -- | jumped |
| VICI | 12.3% | no prices | | | | |

Book beta: --. Arena positions logged beside it: 13.
