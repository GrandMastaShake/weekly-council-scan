# Four flags on every booked pick

Facts known before Monday's open, written beside each booked position and scored after Friday's close (lab Pass 68).
Lab only: no book changes, no desk reads this, and it is not advice. `lab/forward_flags.py` regenerates this page from
`lab/flags_ledger.json`, which is append-only; edits by hand are overwritten.

Last run: 2026-12-14 12:20. Prices through 2026-12-14. Weeks logged: 2; scored: **1**; waiting on their close: 1; late (not scored): 0.

Nothing is read before 40 scored weeks. Until then the numbers below show direction, not proof.

## The four registered reads

| Flag | On | Flagged / unflagged positions | Split weeks | Mean weekly difference | Newey-West t | Status |
|---|---|---|---|---|---|---|
| up more than 5% the week before | the Council's positions | 1 / 4 | 1 | +6.14% | -- | too early (1 of 40 scored weeks) |
| under its 200-day average | all positions | 3 / 14 | 1 | +11.42% | -- | too early (1 of 40 scored weeks) |
| 20% of its book or more | all positions | 2 / 16 | 1 | -2.90% | -- | too early (1 of 40 scored weeks) |
| reported in the ten days before | all positions | 0 / 18 | 0 | -- | -- | too early (1 of 40 scored weeks) |

The difference is the flagged positions' mean return over SPY less the unflagged ones', Monday's open to Friday's close, in weeks
where both exist. A flag holds at t of -2.24 or lower (+2.24 or higher for the earnings flag) with at least 15 split weeks.

## Every flag on every pool (shown, not judged)

| Flag | On | Flagged / unflagged | Split weeks | Mean weekly difference | t |
|---|---|---|---|---|---|
| up more than 5% the week before | the Arena's positions | 3 / 10 | 1 | -2.94% | -- |
| up more than 5% the week before | all positions | 4 / 14 | 1 | -0.45% | -- |
| under its 200-day average | the Council's positions | 0 / 5 | 0 | -- | -- |
| under its 200-day average | the Arena's positions | 3 / 9 | 1 | +11.27% | -- |
| 20% of its book or more | the Council's positions | 2 / 3 | 1 | +0.64% | -- |
| 20% of its book or more | the Arena's positions | 0 / 13 | 0 | -- | -- |
| reported in the ten days before | the Council's positions | 0 / 5 | 0 | -- | -- |
| reported in the ten days before | the Arena's positions | 0 / 13 | 0 | -- | -- |

## The Council book's market exposure (shown, not judged)

Scored Council weeks: 1. Mean logged beta of the book: +0.24.

| | Weeks | Book less SPY, per week |
|---|---|---|
| Weeks SPY rose | 0 | -- |
| Weeks SPY fell | 1 | -1.34% |
| Book less its beta times SPY | 1 | -3.40% (t --) |

The book here is names and booked weights with no stops and cash at zero; it is not the Tracker's official return.

## The Council's book for the week of 2026-12-14

| Name | Weight | Week before | Against its 200-day | Beta | Last report | Flags up |
|---|---|---|---|---|---|---|
| RBLX | 20.7% | +19.8% | +43.0% | +1.77 | -- | jumped, heavy |
| VICI | 19.7% | -3.4% | -7.5% | +0.09 | -- | under200 |
| MSI | 16.1% | -3.2% | +21.0% | +0.10 | -- | none |
| CSCO | 13.3% | +7.4% | +13.1% | +1.50 | -- | jumped |
| HON | 12.4% | -2.1% | +0.4% | +0.91 | -- | none |

Book beta: +0.71. Arena positions logged beside it: 15.
