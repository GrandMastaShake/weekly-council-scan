# The slow book

Cecil's engine picks on the frozen S&P 500 list, equal weight, bought Monday and held four weeks; no stop,
no exits (Pass 35). `lab/forward_slow.py` regenerates this page each Monday from `lab/slow_ledger.json`,
which is append-only; edits by hand are overwritten.

Last run: 2026-12-14 12:19. Prices through 2026-12-14.

**Status: too early (0 closed cohorts; 12 across three quarters are needed).** Closed cohorts: 0. Mean edge per week of holding: --.

Confirmed needs 12 closed cohorts in three quarters, a mean edge of +0.15% a week of holding, t of 2 and two positive
quarters; rejected at zero or below with 12, or t at -1 or lower with 8. Before that this page shows direction, not proof.

| Monday | Picks | Status | Exit | Picks | Pool | SPY | Edge / wk | First week's edge |
|---|---|---|---|---|---|---|---|---|
| 2026-11-16 (late) | AES, EG, VTRS | closed | 2026-12-11 | missing prices or the week has not started | | | | |
| 2026-11-23 (late) | EG, PRU, ACGL | open | 2026-12-18 | -7.73% | -0.75% | -3.17% | -1.745% | +0.67% |
| 2026-11-30 (late) | EG, PRU, EIX | open | 2026-12-25 | -8.49% | -3.60% | -4.16% | -1.221% | -2.50% |
| 2026-12-07 (late) | PRU, EG, EIX | open | 2027-01-01 | -7.78% | -4.14% | -3.24% | -0.910% | -5.21% |
| 2026-12-14 (late) | SYF, EIX, EG | open | 2027-01-08 | -0.04% | -0.93% | -0.87% | +0.222% | +0.89% |

Open cohorts are marked to the latest close. "Late" means the row was logged after that Monday's open, which is how this
job runs; the picks use only data from before the Monday.
