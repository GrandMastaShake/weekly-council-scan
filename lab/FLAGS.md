# Four flags on every booked pick

Facts known before Monday's open, written beside each booked position and scored after Friday's close (lab Pass 68).
Lab only: no book changes, no desk reads this, and it is not advice. `lab/forward_flags.py` regenerates this page from
`lab/flags_ledger.json`, which is append-only; edits by hand are overwritten.

Last run: 2026-12-21 12:19. Prices through 2026-12-21. Weeks logged: 3; scored: **2**; waiting on their close: 1; late (not scored): 0.

Nothing is read before 40 scored weeks. Until then the numbers below show direction, not proof.

## The four registered reads

| Flag | On | Flagged / unflagged positions | Split weeks | Mean weekly difference | Newey-West t | Status |
|---|---|---|---|---|---|---|
| up more than 5% the week before | the Council's positions | 3 / 7 | 2 | +4.89% | -- | too early (2 of 40 scored weeks) |
| under its 200-day average | all positions | 7 / 27 | 2 | +1.91% | -- | too early (2 of 40 scored weeks) |
| 20% of its book or more | all positions | 3 / 33 | 2 | -3.12% | -- | too early (2 of 40 scored weeks) |
| reported in the ten days before | all positions | 0 / 36 | 0 | -- | -- | too early (2 of 40 scored weeks) |

The difference is the flagged positions' mean return over SPY less the unflagged ones', Monday's open to Friday's close, in weeks
where both exist. A flag holds at t of -2.24 or lower (+2.24 or higher for the earnings flag) with at least 15 split weeks.

## Every flag on every pool (shown, not judged)

| Flag | On | Flagged / unflagged | Split weeks | Mean weekly difference | t |
|---|---|---|---|---|---|
| up more than 5% the week before | the Arena's positions | 7 / 19 | 2 | -4.96% | -- |
| up more than 5% the week before | all positions | 10 / 26 | 2 | -2.05% | -- |
| under its 200-day average | the Council's positions | 1 / 9 | 1 | -3.06% | -- |
| under its 200-day average | the Arena's positions | 6 / 18 | 2 | +1.08% | -- |
| 20% of its book or more | the Council's positions | 3 / 7 | 2 | -2.15% | -- |
| 20% of its book or more | the Arena's positions | 0 / 26 | 0 | -- | -- |
| reported in the ten days before | the Council's positions | 0 / 10 | 0 | -- | -- |
| reported in the ten days before | the Arena's positions | 0 / 26 | 0 | -- | -- |

## The Council book's market exposure (shown, not judged)

Scored Council weeks: 2. Mean logged beta of the book: +0.48.

| | Weeks | Book less SPY, per week |
|---|---|---|
| Weeks SPY rose | 1 | -2.20% |
| Weeks SPY fell | 1 | -1.34% |
| Book less its beta times SPY | 2 | -2.35% (t --) |

The book here is names and booked weights with no stops and cash at zero; it is not the Tracker's official return.

## The Council's book for the week of 2026-12-21

| Name | Weight | Week before | Against its 200-day | Beta | Last report | Flags up |
|---|---|---|---|---|---|---|
| VICI | 20.9% | +0.4% | -6.7% | +0.08 | -- | under200, heavy |
| TDG | 19.9% | -1.3% | +5.5% | +0.60 | -- | none |
| AMT | 18.8% | +4.8% | +12.5% | -0.06 | -- | none |
| HON | 13.1% | -0.1% | +0.7% | +0.94 | -- | none |
| NXPI | 12.1% | +8.6% | +9.9% | +1.87 | -- | jumped |

Book beta: +0.48. Arena positions logged beside it: 15.
