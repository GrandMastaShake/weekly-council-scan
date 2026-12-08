# Gemini sources graph

Rendered by `python tools/gemini_sources/build_gemini_sources.py`. Do not edit by hand.

**120 Gemini docs in 2 streams, 1035 links (916 into this repo's files), 2 missing days, 0 lint findings.**

## Map

```mermaid
flowchart LR
  r_arena["arena"]
  r_data["data"]
  r_macro["macro"]
  r_portfolio["portfolio"]
  r_reports["reports"]
  r_scorecards["scorecards"]
  r_screen["screen"]
  r_wiki["wiki"]
  s_post_bell["Gemini: post-bell"]
  s_pre_bell["Gemini: pre-bell"]
  s_post_bell -->|3| r_arena
  s_post_bell -->|55| r_data
  s_post_bell -->|81| r_portfolio
  s_post_bell -->|58| s_pre_bell
  s_post_bell -->|7| r_reports
  s_post_bell -->|17| r_scorecards
  s_post_bell -->|271| r_wiki
  s_pre_bell -->|64| r_data
  s_pre_bell -->|1| r_macro
  s_pre_bell -->|60| r_portfolio
  s_pre_bell -->|2| s_post_bell
  s_pre_bell -->|30| r_reports
  s_pre_bell -->|22| r_scorecards
  s_pre_bell -->|1| r_screen
  s_pre_bell -->|304| r_wiki
```

Links between docs of the same stream (red teams, syntheses, follow-ups) are left off the map; the stream table counts them.

## Streams

| Stream | Runner | Docs | First | Last | Links to repo | Links between docs |
|---|---|---|---|---|---|---|
| post-bell | gemini-spark | 59 | 2026-09-11 | 2026-12-04 | 434 | 87 |
| pre-bell | gemini-spark | 61 | 2026-09-14 | 2026-12-07 | 482 | 32 |

## Most linked files in this repo

| File or folder | Gemini docs |
|---|---|
| portfolio/current.yaml | 118 |
| wiki/canary-watch.md | 117 |
| wiki/semiconductors.md | 106 |
| wiki/economic-calendar.md | 91 |
| data/market_state.json | 89 |
| wiki/synthesis.md | 83 |
| wiki/earnings-surveillance.md | 36 |
| wiki/energy.md | 36 |
| wiki/tech.md | 34 |
| wiki/financials.md | 21 |
| wiki/communication-services.md | 15 |
| scorecards/2026-11-02-scorecard.md | 11 |
| wiki/healthcare.md | 11 |
| reports/2026-09-28-report.md | 10 |
| wiki/materials.md | 10 |

Sureness of links: EXTRACTED 366, INFERRED 669, AMBIGUOUS 0.

## Missing days

Days a scheduled stream should have landed a doc, between its first and last filed doc, with no source file here. Either the run did not happen, the doc was empty, or it was never filed.

- post-bell 2026-10-15
- post-bell 2026-10-20

## Empty docs

Docs that were filed but had no body when read. Re-read and summarize them when they fill in.

None.

## Docs that link to nothing

Source files with no links. Add at least one covers or feeds line so the doc is placed in this repo.

None.

## Broken links

Targets that are not a file or folder in this repo and not another source id. Fix the path in the source file (or the file moved).

None.

## Numbering or naming disagreements

Front matter that disagrees with the file path, or values in an odd shape.

None.

## Outside sources

Link targets outside this repo (web links, absolute or parent paths). Provenance links belong in drive:, not in links.

None.

## Lines the script could not place

Lines in source files that do not fit the format. Fix the source file, not the script.

None.

