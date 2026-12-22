# Paper Portfolio Tracker

> *"The Council recommends. The Tracker records. The Scoreboard judges."*

The Paper Portfolio Tracker treats every weekly Council pick as if it were a real trade — with real entry prices, real stop losses, and real P&L.

## How It Works

### Monday Morning (9:17 AM ET)
1. The Weekly Council Scan generates 5 picks with weights
2. The Tracker records **entry prices** for each pick (Monday's price)
3. The Tracker records **SPY entry price** as the benchmark
4. Positions are saved to `current.yaml`

### Friday Close
1. The Tracker fetches **Friday closing prices** for all positions
2. It checks if any **stop losses** were hit during the week
3. It calculates **P&L per position** and **weighted portfolio return**
4. It calculates **alpha vs SPY buy-and-hold**
5. Everything is archived to `history/YYYY-MM-DD.yaml`

### The Next Monday
1. Before opening new positions, the Tracker **closes the prior week**
2. It generates a **scorecard** (`scorecards/YYYY-MM-DD-scorecard.md`)
3. It appends a row to the **Historical Scoreboard** in `scoreboard.md`
4. It recalculates **rolling metrics** (Sharpe, max drawdown, hit rate)

## File Structure

```
portfolio/
  tracker.py          # Main engine — run this
  README.md           # This file
  current.yaml        # Currently open positions (if any)
  metrics.json        # Rolling performance metrics
  history/
    2026-07-15.yaml   # Closed positions from that week
    2026-07-22.yaml
    ...
```

## Metrics Tracked

| Metric | Description |
|--------|-------------|
| **Weighted Return** | Portfolio return weighted by pick allocations |
| **SPY Return** | Buy-and-hold SPY for the same period |
| **Alpha** | Council return minus SPY return |
| **Hit Rate** | % of picks with positive return |
| **Sharpe (4W)** | Risk-adjusted return, 4-week rolling |
| **Max Drawdown** | Worst peak-to-trough decline |
| **Per-Agent Avg Return** | Cecil vs Marky vs Ophelia |
| **Per-Agent Hit Rate** | Who bats above .500? |

## Usage

```bash
# Close prior week + open new week (Monday cron does this)
python portfolio/tracker.py --full 2026-07-21 --report reports/2026-07-21-report.md

# Just close the current week
python portfolio/tracker.py --close 2026-07-21

# Just open a new week
python portfolio/tracker.py --open 2026-07-21 --report reports/2026-07-21-report.md

# Recalculate metrics from history
python portfolio/tracker.py --metrics
```

## Stop Losses

**The -5% CORE stop is in the book from the week of 2026-11-02** (the owner's ruling, after eleven shadow cycles in `exit-shadow.md`: five firings in 37 CORE position-weeks, five helped, none hurt).

- `--open` books every name as **CORE** with `stop_pct: -5.0` and `stop_loss` = entry x 0.95, unless `--spec T1,T2` names it. A **SPEC** name is booked with no stop; the -8% SPEC stop stays in shadow. The report's exit-shadow section says which names are SPEC.
- `--close` reads the entry and the week's daily bars from **one** adjusted download (the same-snapshot rule of #112), and stops a CORE name out on the first session whose **Low** trades at or under the stop. The fill is the stop level, or the bar's **Open** when it opens through the stop (`stop_fill: gap_open`): the next print after the touch is the open itself. The stopped weight sits in cash for the rest of the week. Exit reason `"stop_loss"`, with `exit_date` and `stop_fill`; the week carries `stops_fired`.
- Anything else exits at Friday close with reason `"week_end"`.
- `--arm-stops DATE` gives an open week booked before the rule its tiers and stops (used once, for 2026-11-02). Weeks before that in `history/` carry `stop_loss: null` and are scored as they were.

The thesis-invalidation lines (sector closes) are **not** stops in the book, and from the scan of 2026-12-28 they are not re-entry blocks either (the owner's ruling of 2026-12-22, after lab Pass 72): a fired sector line is a note in the report and blocks no name. The lines are still scored in `exit-shadow.md`.

## Data Sources

- **Entry/exit prices:** Yahoo Finance via `yfinance` (same as the scan pipeline)
- **Benchmark:** SPY
- **Stop checking:** Intra-week daily closes
- **Entry check:** a Monday open is booked only when it lies inside that day's own low-high range. If the Monday bar is at the provider and its open does not, `--open` books nothing, writes nothing and exits 2. Run it again later, and the next day if it still refuses after the close: the entry is date-pinned, so a later run reads the same bar. Never book by hand.

## Integration with Monday Cron

The Monday cron job now runs the Tracker as part of its workflow:

```
1. Close prior week's positions (if any)
2. Generate scorecard + update scoreboard
3. Recalculate metrics
4. Run new Council Scan
5. Record new entry prices
6. Push everything to GitHub
```

## Honesty Rules

1. **No cherry-picking.** If the Council picks it, the Tracker trades it. No exceptions.
2. **No late entries.** Monday's price is the price. No "I would have entered lower."
3. **No early exits.** Unless a stop hits, Friday close is the exit. No "I felt like selling."
4. **Cash counts.** If the Council allocates 60% cash, the Tracker earns 0% on that 60%. No free rides.

> *"The difference between a guru and a fraud is a paper portfolio that actually gets graded."*

---

*The Tracker is neutral. It does not care about your thesis. It cares about your price.*
