# The Butterfly Net

The owner's small and mid-cap setup finder (2026-09-23), named the Butterfly
Net on 2026-09-24: names in a rising 120-day channel that have pulled back
into the channel's lower half, with the MACD histogram crossing up or
turning, sorted by how much overhead supply sits above them ("clean air",
Alex's rule). Tier A is a clean setup with clean air; B a clean setup with
overhead in the way; C the almost-there names under $50. Rate-sensitive
names are excluded; biotech is flagged.

## When it runs, and what a report means

- `.github/workflows/daily-screen.yml` casts the net on weekday evenings
  after the US close, for the next session. Since 2026-09-30 a routine on
  the owner's machine (scheduled task ⑨, `crew-9-butterfly-net`) dispatches
  it at about 5:15 PM ET, because GitHub starts its own schedules hours late
  (the 7:17 PM run of 09-29 started at 10:09 PM). The GitHub schedules, 7:17
  PM ET with a retry at 9:43 PM (an hour earlier in winter), stay as the
  backstop when that machine is off. Friday evening's report is Monday's.
- A report dated D, `reports/screen_D.csv` and `.html`, is the list for the
  session of D, built on closes through the session before it. Each report
  says so in its first line.
- The script refuses to run while the session is open (9:30 to 16:00 ET on a
  weekday) and fails the run, which GitHub reports. It drops any daily bar
  that has not closed, and it does not redo a report that already exists.
- It fails, and commits nothing, when the universe download fails, when the
  universe comes back under 1,000 names (the listing's volume is partial),
  or when prices cover less than half of it. A missing day means the
  sources did not answer, not a quiet market.

## Where the listing comes from

- Nasdaq's listing API stopped answering the GitHub runner on 2026-11-10,
  and every run from that evening failed on it. Since 2026-11-12 the
  script reads the universe (cap, price, volume, sector, industry) from the
  first source it has a key for, in the repository's Actions secrets:
  1. `FINVIZ_API_KEY`: the owner's Finviz Elite screener export (the token
     under API and Exports in the Finviz account), filtered to stocks over
     $300M and over $3.
  2. `FMP_API_KEY`: Financial Modeling Prep's company screener.
  3. Neither: Nasdaq's listing as before, so a run by hand on a machine
     Nasdaq still answers needs no key.
- Finviz and FMP name sectors and industries their own way ("Healthcare",
  "Banks - Regional", "Drug Manufacturers - ..."), so a report from them
  reads a little differently from a Nasdaq one; the BIOTECH flag also
  catches "Drug Manufacturers" for that reason.

## Where to see it

- The run page on GitHub (Actions, "Butterfly Net") shows the day's hits as
  tables.
- `reports/latest.html` is always the newest report; `reports/runs.json`
  lists every run: the session it was for, when it ran, whose closes it
  used, the universe and the hits.
- `python screen/daily_screen.py` runs it by hand: after the close it builds
  the next session's report, before the open today's. `--force` runs in the
  session or over an existing report, for a smoke test only; `--date
  YYYY-MM-DD` stamps a re-run.

## The record

Every committed report is a point-in-time record. The Testing Room (`lab/`,
Pass 76) scored the first 66 on 2027-01-01, each name bought at the
session's open and held five sessions. They did no better than random names
from the same screened universe (-0.23 points a week, t -0.5) and did not
beat SPY; tier A did no better than tier B, and the same screen replayed on
the two years before reads the same. So the reports are a watchlist, not a
verdict. Chart-only reads: check catalysts and the daily chart before
acting. The next and last read is after the close of 2027-09-22.

- **2026-09-23**: the owner's own run, seeded into the repo at 10:33 ET.
  This page said "before the open" until 2027-01-01, and the prices say
  otherwise: 75 of the 77 lie inside that day's range and only 6 are the
  close of 2026-09-22. So it is an **intraday** list like the next one, and
  not scored.
- **2026-09-24**: GitHub started the morning schedule five hours late
  (17:00 UTC, 1 PM ET), so this report screened **intraday prices** and a
  part-day volume listing, while its page said "the prior close". It is kept
  as the record of what the run produced, and `runs.json` marks it: not a
  pre-open list, and not to be scored. The evening schedule replaced the
  morning one that day.
