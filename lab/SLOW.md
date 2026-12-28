# The slow book

Cecil's engine picks on the frozen S&P 500 list, equal weight, bought Monday and held four weeks; no stop,
no exits (Pass 35). `lab/forward_slow.py` regenerates this page each Monday from `lab/slow_ledger.json`,
which is append-only; edits by hand are overwritten.

Last run: 2026-12-28 12:18. Prices through 2026-12-28.

**Status: too early (2 closed cohorts; 12 across three quarters are needed).** Closed cohorts: 2. Mean edge per week of holding: -1.717%.

Confirmed needs 12 closed cohorts in three quarters, a mean edge of +0.15% a week of holding, t of 2 and two positive
quarters; rejected at zero or below with 12, or t at -1 or lower with 8. Before that this page shows direction, not proof.

| Monday | Picks | Status | Exit | Picks | Pool | SPY | Edge / wk | First week's edge |
|---|---|---|---|---|---|---|---|---|
| 2026-11-16 (late) | AES, EG, VTRS | closed | 2026-12-11 | missing prices or the week has not started | | | | |
| 2026-11-23 (late) | EG, PRU, ACGL | closed | 2026-12-18 | -7.41% | +1.28% | +0.75% | -2.175% | +0.67% |
| 2026-11-30 (late) | EG, PRU, EIX | closed | 2026-12-25 | -4.84% | +0.19% | +1.48% | -1.259% | -2.50% |
| 2026-12-07 (late) | PRU, EG, EIX | open | 2027-01-01 | -3.62% | -0.44% | +2.08% | -0.795% | -5.21% |
| 2026-12-14 (late) | SYF, EIX, EG | open | 2027-01-08 | +3.62% | +2.88% | +4.58% | +0.187% | -0.42% |
| 2026-12-21 (late) | SYF, ALL, EIX | open | 2027-01-15 | +2.19% | +1.48% | +0.85% | +0.178% | +0.63% |
| 2026-12-28 (late) | ALL, SYF, EIX | open | 2027-01-22 | -0.28% | +0.18% | +0.13% | -0.116% | -0.46% |

Open cohorts are marked to the latest close. "Late" means the row was logged after that Monday's open, which is how this
job runs; the picks use only data from before the Monday.
