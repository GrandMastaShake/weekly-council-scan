# Four flags on every booked pick

Facts known before Monday's open, written beside each booked position and scored after Friday's close (lab Pass 68).
Lab only: no book changes, no desk reads this, and it is not advice. `lab/forward_flags.py` regenerates this page from
`lab/flags_ledger.json`, which is append-only; edits by hand are overwritten.

Last run: 2026-12-07 12:19. Prices through 2026-12-07. Weeks logged: 1; scored: **0**; waiting on their close: 1; late (not scored): 0.

Nothing is read before 40 scored weeks. Until then the numbers below show direction, not proof.

## The four registered reads

| Flag | On | Flagged / unflagged positions | Split weeks | Mean weekly difference | Newey-West t | Status |
|---|---|---|---|---|---|---|
| up more than 5% the week before | the Council's positions | 0 / 0 | 0 | -- | -- | too early (0 of 40 scored weeks) |
| under its 200-day average | all positions | 0 / 0 | 0 | -- | -- | too early (0 of 40 scored weeks) |
| 20% of its book or more | all positions | 0 / 0 | 0 | -- | -- | too early (0 of 40 scored weeks) |
| reported in the ten days before | all positions | 0 / 0 | 0 | -- | -- | too early (0 of 40 scored weeks) |

The difference is the flagged positions' mean return over SPY less the unflagged ones', Monday's open to Friday's close, in weeks
where both exist. A flag holds at t of -2.24 or lower (+2.24 or higher for the earnings flag) with at least 15 split weeks.

## Every flag on every pool (shown, not judged)

| Flag | On | Flagged / unflagged | Split weeks | Mean weekly difference | t |
|---|---|---|---|---|---|
| up more than 5% the week before | the Arena's positions | 0 / 0 | 0 | -- | -- |
| up more than 5% the week before | all positions | 0 / 0 | 0 | -- | -- |
| under its 200-day average | the Council's positions | 0 / 0 | 0 | -- | -- |
| under its 200-day average | the Arena's positions | 0 / 0 | 0 | -- | -- |
| 20% of its book or more | the Council's positions | 0 / 0 | 0 | -- | -- |
| 20% of its book or more | the Arena's positions | 0 / 0 | 0 | -- | -- |
| reported in the ten days before | the Council's positions | 0 / 0 | 0 | -- | -- |
| reported in the ten days before | the Arena's positions | 0 / 0 | 0 | -- | -- |

## The Council book's market exposure (shown, not judged)

Scored Council weeks: 0. Mean logged beta of the book: --.

| | Weeks | Book less SPY, per week |
|---|---|---|
| Weeks SPY rose | 0 | -- |
| Weeks SPY fell | 0 | -- |
| Book less its beta times SPY | 0 | -- (t --) |

The book here is names and booked weights with no stops and cash at zero; it is not the Tracker's official return.

## The Council's book for the week of 2026-12-07

| Name | Weight | Week before | Against its 200-day | Beta | Last report | Flags up |
|---|---|---|---|---|---|---|
| BIIB | 21.1% | +14.1% | +43.4% | +0.47 | -- | jumped, heavy |
| ALL | 21.0% | -1.5% | +14.2% | -0.21 | -- | heavy |
| TGT | 18.7% | +2.8% | +27.3% | +0.35 | -- | none |
| TROW | 12.8% | -2.1% | +1.4% | +0.81 | -- | none |
| REGN | 11.4% | +2.7% | +34.2% | +0.11 | -- | none |

Book beta: +0.24. Arena positions logged beside it: 14.
