# Shadow Book -- Engine Divergence Log

> **Living Document.** When the booked portfolio diverges from what the engine *should* have produced -- engine fixes, data outages, manual overrides -- the alternate book is logged here.
> The official book (`portfolio/current.yaml` + Tracker P&L) is **never rewritten**. The Shadow Book exists so the lessons stay findable and the counterfactual stays measurable.

## Format

| Field | Meaning |
|---|---|
| **Week** | Monday scan date |
| **Trigger** | Why the books diverge (engine fix, data outage, override) |
| **Booked** | The official picks -- what the Tracker measures |
| **Shadow** | What the corrected engine would have picked on the same data |
| **Overlap** | Tickers in both books |
| **Resolution** | What happened next (fix version, counterfactual review) |

---

## Entries

### Week of 2026-12-28 -- MEASUREMENT ONLY: the book the ended re-entry block would have made (Shadow K, block kept); the official book is the engine's own five under the owner's ruling of 2026-12-22; no code change at STEP 00

**Trigger:** STEP 2 check 7 asks for one entry in a week when a booked pick sits on a sector line that fired. ALL sits on XLF $56.03 and HCA on XLV $181.30, the lines that fired on Dec 10. Both funds closed back over them on Thursday Dec 24, a half day (XLF $56.10, XLV $181.48), and wiki/synthesis.md Section 5 has Marky's desk flat both, waiting for a regular-session close. By the reading the reports of 2026-11-23 through 2026-12-21 used (the block ends when the fund closes back over the fired line with its desk back in), both blocks would still have stood this morning. That reading is the scorer's, kept here so the measurement stays on one definition. Under the ruling nothing is blocked and this entry changes nothing in the book. Vote weights Cecil 33.0% / Ophelia 36.5% / Marky 30.5%.

**Code update, recorded here because the spec asks for it:** STEP 00 compared 22 pipeline files with GitHub main (sha f8d8b48) and changed none. The real scan ran once, at about 08:28 ET. The block-kept book is a rerun of the same code on a copy of the state directory with every Financials and Healthcare name passed over at ranking, run after the Arena pin (08:50 ET); nothing was written to the real state.

**Booked (official):** RBLX 21.7% / ALL 20.2% / HCA 18.1% / CSCO 12.3% / VICI 12.3% / cash 15.4%.

**Shadow K (block kept):** RBLX 21.7% / VICI 19.7% / AMZN 17.7% / CSCO 12.3% / HON 12.3% / cash 16.3%. Engine proposals in that run: Cecil VICI / HON / EOG, Marky AMZN / DPZ / TDG, Ophelia RBLX / CSCO / META (unchanged).

**Overlap:** RBLX and CSCO (both books, same weights); VICI (both, 12.3% official against 19.7% shadow); ALL and HCA (official only); AMZN and HON (Shadow K only).

**Resolution:** to be computed 2027-01-04 (date-pinned Mon 2026-12-28 close -> Thu 2026-12-31 close, the week's last session; per-pick, the shadow, the official book on the same basis; XLC vs $110.59, XLF vs $54.05, XLV vs $172.85, XLK vs $160.45, XLRE vs $42.83; XLF vs $56.03 and XLV vs $181.30 for the old block, and Monday's closes vs $55.31 and $180.30; the 10Y vs 5.00% and 5.10%; VIX vs 22; SPY vs $737.04). **Three questions, written before the answers are known:** (1) Do ALL and HCA beat AMZN, HON and the extra VICI weight, a third week of the block costing money, or does the first week after the ruling go the other way? (2) Do XLF and XLV hold over $56.03 and $181.30 on regular sessions, or does Monday void Thursday's half-day closes? (3) RBLX, booked again thirteen days after its stop: does the -5% stop fire again, and does the name finish above or below it?

---

### Week of 2026-12-21 -- RE-ENTRY BLOCK on XLF and XLV, second week (neither fund closed back over its line); the book is the engine rerun without Financials and Healthcare; 39.7% on the XLRE line into Wednesday's PCE; a four-session week; no code change at STEP 00

**Trigger:** the Dec 14 block ends when a fund closes back over its fired line with its desk back in. XLF's best close last week was $54.91 against $56.03 and XLV's was $178.40 against $181.30; both desks are flat. The engine's first run (ALL, TDG, AMT, BIIB, PGR) therefore holds three blocked names (ALL, PGR on XLF; BIIB on XLV). Vote weights Cecil 32.3% / Ophelia 36.5% / Marky 31.1%.

**Code update, recorded here because the spec asks for it:** STEP 00 compared 22 pipeline files with GitHub main (sha af0198b) and changed none. The real scan ran once; the blocked book is a rerun of the same code on a copy of the state directory with Financials and Healthcare names passed over at ranking.

**Booked (official):** VICI 20.9% / TDG 19.9% / AMT 18.8% / HON 13.1% / NXPI 12.1% / cash 15.2%.

**Shadow B (the engine's first book, block lifted):** ALL 21.2% / TDG 19.4% / AMT 18.4% / BIIB 12.9% / PGR 12.8% / cash 15.2%. A second measurement of what the block costs or saves; the first, last week, cost 0.64pp.

**Overlap:** TDG and AMT (both books, at slightly different weights); VICI, HON, NXPI (official only); ALL, BIIB, PGR (Shadow B only).

**Resolution (scored 2026-12-28, date-pinned Mon 2026-12-21 close -> Thu 2026-12-24 close, four sessions, the week's last):** per-pick VICI +2.42% / TDG +1.51% / AMT +2.62% / HON +2.13% / NXPI -1.77%; Shadow B's ALL +2.51%, BIIB +2.37%, PGR +2.65%. Sector lines: XLRE held over $43.19 (closes $43.94 / $44.24 / $44.64 / $45.17); XLI held over $155.81 (closes $166.75 / $166.44 / $168.57 / $169.66); SMH held over $413.06 (closes $465.93 / $443.85 / $451.68 / $448.65, low $436.88 Wednesday). **The block's lines: XLF closed back over $56.03 on Thursday's half day** (closes $54.95 / $55.25 / $55.52 / $56.10) **and XLV closed back over $181.30 the same day** (closes $178.06 / $178.54 / $179.76 / $181.48); both desks stayed flat because the close came on a half day (wiki/synthesis.md Section 5). The 10Y (^TNX) closed 5.01 / 5.01 / 5.03 / 5.03, over 5.00% on every close; VIX closed 17.00 / 17.35 / 15.68 / 14.82, under 22 all week; SPY +1.20% on this basis, closes $731.48 / $728.70 / $734.44 / $740.23, over $735.89 on Thursday only. Official book on the same hold-to-Thursday basis **+1.36%**. Tracker-measured from validated Monday opens on the adjusted snapshot, four sessions, last close Thu Dec 24: +1.32% vs SPY +1.22%, alpha +0.10%, hit rate 80%; one CORE stop fired, at the level (NXPI -5.00% on Tuesday Dec 22: open $260.99, low $257.68, stop $258.30, `stop_fill: stop_level`); AMT +3.52%, HON +3.18% (entry restated to $227.26 on the adjusted snapshot), VICI +2.64%, TDG +1.47%. **Shadow B +1.95% (delta +0.59pp vs the official same-basis book)**.

**Three questions, written before the answers were known:** (1) Does Shadow B beat the official book a second time, and does XLF close back over $56.03 or XLV over $181.30? (2) Does XLRE close under $43.19 with VICI and AMT both on it, and what did Wednesday's core PCE and the 10-year do that day? (3) HON, booked again five days after its stop: does the -5% stop fire a second time, and does the name finish above or below it?

**Answers (written 2026-12-28, after the result):** (1) **Shadow B beat the official book a second time on the Monday-close basis, by +0.59pp**, and both funds closed back over their lines, on Thursday's half day only. The difference is NXPI (-1.77%) against ALL +2.51%, BIIB +2.37% and PGR +2.65%; VICI and HON made about what the blocked names made. As booked, with NXPI stopped at -5.00%, the gap is wider. Two weeks, two costs (0.64pp, then 0.59pp). The owner ended the block on 2026-12-22; this entry is its last scored week as a rule of the book. (2) **XLRE did not close under $43.19** (lowest close $43.94); core PCE came in at +0.2% m/m and 3.4% y/y (wiki/economic-calendar.md) and the 10-year closed at 5.03% that day; VICI and AMT both rose. (3) **HON's stop did not fire**: its lowest low was -0.52% from its entry and it finished +3.18%. The stop that fired was NXPI's, and NXPI finished above it.

---

### Week of 2026-12-14 -- RE-ENTRY BLOCK on XLF and XLV (both fired Thursday, neither recovered); the book is the engine rerun without Financials and Healthcare; the top weight (RBLX) is uncovered after a 19.8% week; no code change at STEP 00

**Trigger:** the Dec 7 report set the rule (a fired sector line blocks its names the next Monday). XLF closed under $56.03 on Thursday and Friday ($54.31) and XLV under $181.30 on Thursday and Friday ($179.46); neither fund is back over its line and the desks are flat or at core size. The engine's first run (RBLX, ALL, AMGN, CSCO, TROW) therefore holds three blocked names (ALL, TROW on XLF; AMGN on XLV), and the same rule blocks every promotion on either line. Vote weights Cecil 33.6% / Ophelia 36.4% / Marky 30.0%.

**Code update, recorded here because the spec asks for it:** STEP 00 compared 22 pipeline files with GitHub main (sha 16c48d5) and changed none. The real scan ran once; the blocked book is a rerun of the same code on a copy of the state directory with Financials and Healthcare names passed over at ranking.

**Booked (official):** RBLX 20.7% / VICI 19.7% / MSI 16.1% / CSCO 13.3% / HON 12.4% / cash 17.8%.

**Shadow B (the engine's first book, block lifted):** RBLX 20.7% / ALL 20.0% / AMGN 16.9% / CSCO 13.3% / TROW 12.3% / cash 16.8%. A measurement of what the block costs or saves: ALL and TROW lost 6.3% and 6.4% (Monday close to Friday close) last week, AMGN 2.7% on the week; ALL at RSI 37.4 and TROW at 31.1 are oversold and the fund is 3.1% under its line.

**Shadow R (RBLX's weight left in cash):** VICI 19.7% / MSI 16.1% / CSCO 13.3% / HON 12.4% / cash 38.5%. A measurement, not a bookable book: it would breach the owner's 20% cash cap, and no rule removes a name for lack of coverage. The difference from the official book is what the uncovered top weight adds or costs.

**Overlap:** RBLX and CSCO (official and Shadow B); VICI, MSI, HON (official and Shadow R); ALL, AMGN, TROW (Shadow B only).

**Resolution (scored 2026-12-21, date-pinned Mon 2026-12-14 close -> Fri 2026-12-18 close, five sessions):** per-pick RBLX +1.91% / VICI -2.53% / MSI +0.68% / CSCO +10.05% / HON +1.49%; Shadow B's ALL +2.58%, AMGN +0.15%, TROW -0.82%. Sector lines: **XLK closed under $153.46 on Monday ($153.19) and Tuesday ($152.00), the line under CSCO and MSI, then finished the week at $168.27**, closes $153.19 / $152.00 / $156.54 / $165.48 / $168.27; XLC held over $104.85 (closes $108.85 / $108.01 / $108.80 / $111.12 / $113.99); XLRE held over $43.16 (closes $43.54 / $43.51 / $43.76 / $44.21 / $44.30, lowest $43.51, 35 cents over); XLI held over $155.81 (closes $162.15 / $159.19 / $160.12 / $163.64 / $165.98). **The block's lines: XLF never closed back over $56.03** (closes $53.66 / $52.81 / $53.17 / $54.25 / $54.91) **and XLV never closed back over $181.30** (closes $178.40 / $175.89 / $176.34 / $177.80 / $178.04). The 10Y (^TNX) closed 4.86 / 4.84 / 4.89 / 4.97 / 4.98, under 5.00% all week; VIX closed 24.61 / 25.40 / 23.77 / 20.38 / 17.39, over 22 on three closes; SPY +4.30% on this basis and under its 200-day on every close. Official book on the same hold-to-Friday basis **+1.53%**. Tracker-measured from validated Monday opens on the adjusted snapshot: -0.31% vs SPY +3.14%, alpha -3.45%, hit rate 40%; two CORE stops fired, both through a gap (RBLX -5.47% at Tuesday's $69.50 open, under its $69.85 stop; HON -5.00% on Wednesday, entry restated to $228.11 by the tracker's adjusted snapshot, stop $216.70); CSCO +9.99%, MSI +1.67%, VICI -0.78%. **Shadow B +2.17% (delta +0.64pp vs the official same-basis book)**. **Shadow R +1.13% on its own weights (delta -0.40pp; 38.5% cash earns nothing here)**.

**Three questions, written before the answers were known:** (1) Do ALL, TROW and AMGN, the blocked names, beat the five that replaced them (Shadow B against the official book), and does XLF close back over $56.03 this week? (2) RBLX: does the -5% stop fire, and is the name's week better or worse than the cash it displaced (Shadow R)? (3) Does XLK close under $153.46 with two legs on it (CSCO and MSI), or does XLRE close under $43.16 with VICI alone on it?

**Answers (written 2026-12-21, after the result):** (1) **The blocked names beat the replacements by +0.64pp on the same basis, and XLF did not close back over $56.03** (best close $54.91, Friday). ALL +2.58%, AMGN +0.15%, TROW -0.82% against VICI -2.53%, MSI +0.68%, HON +1.49%: the block cost about two thirds of a point this week, on a Monday-close basis that does not see either book's stops. (2) **RBLX's stop fired on Tuesday through a gap** (open $69.50 under $69.85; low $67.69) and booked -5.47%; held to Friday from its open the name was -2.28%, so the stop cost 3.19pp of the position. Against the cash it displaced (Shadow R), the name added 0.40pp on the Monday-close basis and subtracted 1.13 points of the book as booked (20.7% x -5.47%). (3) **XLK closed under $153.46 on Monday and Tuesday with both legs on it, and both legs then finished up**: CSCO +9.99% and MSI +1.67% as booked. XLRE did not close under $43.16. The line that fired was the wrong signal this time; it is scored in exit-shadow.md.

---

### Week of 2026-12-07 -- the engine's own five, no trigger block; the top weight (BIIB) is uncovered and one session past an 18.7% day; Cecil's column, a fifth observation; no code change at STEP 00

**Trigger:** no gate fired, so this entry is two measurements the Council asked for in its deliberation rather than a divergence the engine produced. (a) Ophelia's engine put BIIB first (macro score 106, confidence 83.5) and the consensus booked it at 21.1%, the top weight; BIIB is in no sector page and rose 18.7% on Thu 2026-12-03 on Phase 3 data (reports/2026-12-07-report.md, Dissonance #1). (b) Cecil's engine ranks ALL first again and his hand-run column fails it a twelfth time (Dissonance #3). Vote weights Cecil 35.1% / Ophelia 34.2% / Marky 30.6%.

**Code update, recorded here because the spec asks for it:** STEP 00 compared 22 pipeline files with GitHub main (sha b40504a) and changed none. The scan ran once, on code equal to main; there is no other-code book.

**Booked (official):** BIIB 21.1% / ALL 21.0% / TGT 18.7% / TROW 12.8% / REGN 11.4% / cash 15.0%.

**Shadow A (Cecil's column, ALL -> VICI at the same weight):** BIIB 21.1% / VICI 21.0% / TGT 18.7% / TROW 12.8% / REGN 11.4% / cash 15.0%. By hand at a 5.022% 10-year: ALL 1.59% yield, 343 bps under, 9.5x forward over 6.1x trailing; VICI 7.31%, 229 bps over, 8.4x forward under 11.4x trailing; TROW (already booked) 4.97%, 5 bps under, 10.5x on both. The column's live record is 1-3.

**Shadow N (BIIB's weight left in cash):** ALL 21.0% / TGT 18.7% / TROW 12.8% / REGN 11.4% / cash 36.1%. A measurement, not a bookable book: it would breach the owner's 20% cash cap, and no rule removes a name for lack of coverage. The difference from the official book is what the uncovered top weight adds or costs.

**Overlap:** TGT, TROW, REGN (all three books); BIIB (official and Shadow A); ALL (official and Shadow N); VICI (Shadow A only).

**Resolution (scored 2026-12-14, date-pinned Mon 2026-12-07 close -> Fri 2026-12-11 close, five sessions):** per-pick BIIB +2.32% / ALL -6.29% / TGT -8.06% / TROW -6.38% / REGN +0.57%; Shadow A's VICI -2.57%. Sector lines: **XLF closed under $56.03 on Thursday ($54.67) and again on Friday ($54.31)**, closes $56.25 / $56.37 / $56.20 / $54.67 / $54.31; **XLV closed under $181.30 on Thursday ($179.64) and Friday ($179.46)**, closes $185.34 / $185.10 / $183.81 / $179.64 / $179.46; XLP held over $87.96 (lowest close $89.28), closes $92.45 / $91.98 / $91.39 / $89.91 / $89.28. The 10Y (^TNX) closed 5.00 / 5.00 / 4.94 / 4.93 / 4.88; VIX closed 23.26 / 21.83 / 20.73 / 26.23 / 23.25, over 22 on three closes; SPY -2.20% on this basis. Official book on the same hold-to-Friday basis **-3.09%**. Tracker-measured from validated Monday opens: -2.69% vs SPY -2.70%, alpha +0.01%, hit rate 40%; three CORE stops fired on Thursday Dec 10 (ALL -5.00% at the level, TROW -5.00% at the level, TGT -7.15% on a gap open at $166.00); BIIB +0.44%, REGN +2.18%. **Shadow A -2.31% (delta +0.78pp vs the official same-basis book)**. **Shadow N -3.58% on its own weights (delta -0.49pp; 36.1% cash earns nothing here)**.

**Three questions, written before the answers were known:** (1) Does XLF close under $56.03 in the week of the hike, and if it does, on which day, and how much of ALL's and TROW's week came after that close? (2) BIIB: does the -5% stop fire, and is the name's week better or worse than the cash it displaced? (3) The column's fifth observation: VICI against ALL, in a week the 10-year is back over 5.00%.

**Answers (written 2026-12-14, after the result):** (1) **XLF closed under $56.03 on Thursday, the day of the CPI print, and both names were already out:** ALL's stop filled at $260.97 and TROW's at $99.38 (booked at $99.61 on the adjusted snapshot) that same day. ALL made -6.29% and TROW -6.38% on the Monday-close basis; the stops, not the line, did the work: exiting at Thursday's close would have booked ALL -5.16% and TROW -6.85% from their opens, against -5.00% each at the stops. (2) **BIIB's stop did not fire** (lowest low $292.06, -2.97% from its open) and the name made +2.32% Monday close to Friday close, the better of the two healthcare names' week only against REGN's +0.57% by a small margin: the 21.1% in an uncovered name cost nothing this week. Shadow N, without it, would have booked -3.58%. (3) **The column's fifth observation: VICI -2.57% against ALL -6.29%** -- VICI won by 3.72 points in a week the 10-year closed under 5.00%. The column's record is now 2-3. XLF's and XLV's lines both fired on one close, under 66.3% of the book (BIIB, ALL, TROW, REGN), which is the book-level event the exit-shadow addendum describes.

---

### Week of 2026-11-30 -- RE-ENTRY BLOCK LIFTED on ALL and PGR (XLF back over $55.03 Monday, three closes over its 50-day); the book is the engine's own five; Cecil's column, a fourth observation; STEP 00 code update before the scan

**Trigger:** STEP 2 check 7, read the other way. Last Monday ALL and PGR were blocked because the XLF line under them ($55.03) had fired on Fri 2026-11-20. XLF closed $55.65 on Mon Nov 23, back over that line, then $56.11 / $56.51 / $57.16, three closes over its 50-day ($55.86); the financials desk put its first add back and its page lists $55.03 as the old Council stop, "The close under it on Nov 20 was not followed through". The Council lifted the block and booked the engine's book unchanged, with a new and higher XLF line at the 50-day ($55.86). Vote weights Cecil 36.0% / Ophelia 32.4% / Marky 31.6%. See reports/2026-11-30-report.md, Data Integrity Note 4 and Dissonance #1.

**Code update, recorded here because the spec asks for it:** STEP 00 brought six pipeline files up to GitHub main (sha 81ab753) before the scan: config/tickers.py, engines/ophelia.py, fetch_market_data.py, run_scan.py, scripts/backfill_weekly.py, utils/data_utils.py -- the three commits of 2026-11-25 (report context from committed data; Ophelia's reason line; KVUE and ROKU out of the feed list, universe 274 -> 272). The scan ran once, on the updated code. No run was made on the old code, so there is no old-code book and no divergence is measured; none of the three commits touches a scoring path for a name in this book.

**Booked (official):** ALL 21.2% / ORLY 19.8% / DUK 15.3% / PGR 12.8% / AAPL 11.1% / cash 19.8%.

**Shadow K (the XLF block kept on ALL, PGR and TROW -- no Cecil name, as last week):** DUK 21.9% / ORLY 23.0% / AAPL 14.3% / EIX 12.5% / TGT 8.3% / cash 20.0%. The engine's risk controls re-run on the five surviving names, then the 15% floor (76.9% invested), then the owner's cap raise to 80.0% with Ophelia's sleeve frozen (HY OAS 377 > 300) and the 3.1 points going to Marky's three names in proportion. With no exclusions the same procedure reproduces the booked weights to the tenth. The difference from the official book is what lifting the block costs or saves.

**Shadow A (Cecil's column, ALL -> TROW at the same weight):** TROW 21.2% / ORLY 19.8% / DUK 15.3% / PGR 12.8% / AAPL 11.1% / cash 19.8%. By hand at a 4.936% 10-year: ALL 1.60% yield, 334 bps under, 9.4x forward over 6.1x trailing; TROW 4.84%, 10 bps under, 10.8x on both. The column's live record is 1-2.

**Overlap:** ORLY, DUK, AAPL (all three books); PGR (official and Shadow A); ALL (official only); EIX, TGT (Shadow K only); TROW (Shadow A only).

**Resolution (scored 2026-12-07, date-pinned Mon 2026-11-30 close -> Fri 2026-12-04 close, five sessions):** per-pick ALL +0.54% / ORLY -3.73% / DUK +0.99% / PGR -1.08% / AAPL -2.30%; the shadows' other names EIX +2.52% / TGT +3.42% / TROW -0.83%; sector lines, none fired: XLF closes $56.87 / $56.84 / $57.21 / $56.60 / $56.45 against $55.86 (Thursday's low $56.03); XLY $120.29 / $121.41 / $121.36 / $120.77 / $119.95 against $115.03; XLU $43.56 / $43.89 / $44.50 / $44.65 / $44.41 against $42.09; XLK $161.85 / $165.54 / $164.07 / $167.09 / $160.81 against $148.09. The 10Y closed 4.92 / 5.05 / 5.08 / 5.08 / 5.02: back over 5.00% from Tuesday, so the reversal carried beside DUK fired on the second session and DUK rose anyway. VIX closed 21.96 / 19.26 / 18.38 / 18.46 / 21.67, under 22 on every close; SPY closed over its 200-day Tuesday to Thursday and back under it Friday ($728.08); SPY -0.66% on this basis. Official book on the same hold-to-Friday basis **-0.87%**; **Tracker-measured from validated Monday opens: -2.14% vs SPY -0.51%, alpha -1.63%**, one of five green, and **ORLY stopped Thursday at $91.04** (low $90.63; Friday's close $91.07, so the stop cost three hundredths of a point of the position against holding). **Shadow K -0.37% (delta +0.49pp vs the official same-basis book)** -- the book with the XLF block kept beat the booked one. **Shadow A -1.16% (delta -0.29pp)** -- the column's name lost to the engine's.

**Three questions, written before the answers were known:** (1) Was one week enough? Does XLF hold its 50-day through ISM, Huang's testimony and payrolls, and do ALL and PGR beat EIX and TGT, the names that would have taken their room? (2) Does the column get its second win, or its third loss: TROW against ALL? (3) AAPL's line is 7.5% away and its stop 5%: if either speaks this week, which one, and did the fund's line tell the Council anything the stop did not?

**Answers (written 2026-12-07, after the result):** (1) **XLF held its 50-day and the names under it lost anyway.** The fund never closed under $55.86 (lowest close $56.45, Friday). ALL made +0.54% and PGR -1.08% on this basis; EIX made +2.52% and TGT +3.42%, the two names that would have taken their room. Keeping the block was worth 0.49pp. That is the first week on this log in which the book that respected a fired line beat the one that did not after the line had been recovered: one observation, and it says one week was not enough. Cecil's own levels, carried beside the fund's: ALL closed under $263.35 on Tuesday ($261.72) and Thursday ($262.86) with XLF over its line both days; PGR closed under $234.24 on Monday ($231.66) and stayed under it all week. Both of his levels fired; the fund's did not. (2) **A third loss: the column is 1-3.** TROW -0.83% against ALL +0.54%; the swap would have cost 0.29pp. (3) **Neither spoke.** AAPL's low was $343.72 on Thursday, 4.27% under its open and 77 cents of a point from the stop ($341.10); XLK's lowest close was $160.81, 8.6% over its line. The name fell 3.67% from its open with nothing under it but the stop, which is what Marky conceded on Monday.

---

### Week of 2026-11-23 -- TRIGGER BLOCK: ALL (XLF $55.03, fired Friday) and AES (XLU $43.79, fired Tuesday), PGR blocked as a promotion; CASH CAP met by PROMOTION (PG, SHW) with Ophelia's sleeve FROZEN; no Cecil name in the book

**Trigger:** STEP 2 check 7. The engine's book was ALL 19.0 / TGT 18.4 / AES 17.2 / EIX 15.1 / ORLY 10.2 (80.0% invested after the 15% floor and the cap raise; vote weights Cecil 38.4% / Ophelia 31.6% / Marky 30.0%). Last week's thesis lines under ALL and AES both fired: XLF closed $54.57 on Friday under the Council's $55.03 line, and XLU closed $43.42 on Tuesday under $43.79. A pick whose own trigger has already failed is not booked, and a fired leg is a re-entry block (the owner's ruling, exit-shadow.md header). PGR (Cecil #3) was blocked as a promotion on the XLF line (the 2026-10-12 precedent). PG (Marky #3) and SHW (Ophelia #3) were promoted. The weights are the engine's own risk controls re-run on the five surviving names (30% per name; sponsor cap 50% with two sponsors), then the 15% floor (74.3% invested), then the owner's cap raise to 80.0% with Ophelia's sleeve frozen (HY OAS 352 > 300) and the 5.7 points going to Marky's three names in proportion. See reports/2026-11-23-report.md, Data Integrity Notes 3 and 4.

**The evidence going in:** the trigger block's record on XLF is long (ALL was blocked five straight weeks to 2026-10-12, and the books that ignored fired lines lost to the booked ones by 1.41pp and 0.62pp in the two weeks scored like-for-like). Against it this week: neither blocked name traded with its sector last week (ALL -1.11% from the open while XLF lost 7.00%; AES +0.74% while XLU lost 3.07%). The freeze rule: two receipts in its own direction before this week.

**Booked (official):** EIX 25.5% / TGT 23.1% / ORLY 17.0% / PG 8.1% / SHW 6.3% / cash 20.0%.

**Shadow E (the engine's book as proposed, no trigger block):** ALL 19.0% / TGT 18.4% / AES 17.2% / EIX 15.1% / ORLY 10.2% / cash 20.0%. Cecil 36.2%, Marky 28.6%, Ophelia 15.1%. The difference from the official book is what the two blocks cost or save.

**Shadow U (the booked names with Ophelia's sleeve unfrozen -- the cap raise spread over all five in proportion):** EIX 27.4% / TGT 22.0% / ORLY 16.1% / PG 7.7% / SHW 6.8% / cash 20.0%. The difference from the official book is what the freeze rule costs or saves, in the first week its own variable (HY OAS, 320 -> 352) moved the way the rule assumes.

**Overlap:** TGT, EIX, ORLY (all three books, at different weights); PG, SHW (official and Shadow U); ALL, AES (Shadow E only).

**Resolution (scored 2026-11-30, date-pinned Mon 2026-11-23 close -> Fri 2026-11-27 close; four sessions, closed Thursday, 1:00 PM close Friday):** per-pick EIX +1.78% / TGT +2.25% / ORLY +2.84% / PG +1.92% / SHW +3.94%; the blocked names ALL +2.73% / AES +0.00% / PGR +3.81%; sector lines, none fired: XLP closes $90.38 / $91.88 / $92.30 / $92.68 against $86.34; XLU $43.32 / $43.40 / $43.61 / $43.73 against $41.91; XLY $116.93 / $117.72 / $117.49 / $119.97 against $111.50 (Wednesday's low $113.85); XLB $49.90 / $50.17 / $51.21 / $52.15 against $48.05; XLF $55.65 / $56.11 / $56.51 / $57.16, back over $55.03 on Monday and never under it again. The 10Y closed 4.92 / 4.90 / 4.85 / 4.94, under 5.00% all week; VIX closed 26.62 / 26.36 / 28.29 / 23.81, under 30 on every close; SPY +0.83% ($722.29 -> $728.32). Official book on the same hold-to-Friday basis **+1.86%**; **Tracker-measured from validated Monday opens: +2.47% vs SPY +0.55%, alpha +1.92%**, five of five green, no stop fired. **Shadow E +1.49% (delta -0.37pp vs the official same-basis book)** -- the engine's book with ALL and AES lost to the booked one. **Shadow U +1.86% (delta -0.00pp)** -- the unfrozen book and the frozen one are the same to the hundredth.

**Three questions, written before the answers were known:** (1) Did the block cost money a week after the two blocked names were two of the three best in the book? ALL and AES against PG and SHW, 36.2 points against 14.4 plus the re-weighting. (2) Does the freeze rule get a third receipt, and for its own reason: does EIX, the name it held back, lose to Marky's three? (3) Two lines sit under 1% (XLY $111.50, XLB $48.05) in a week with VIX at 36: do they fire, and do ORLY and SHW fall with their funds or ignore them the way ALL and AES ignored theirs?

**Answers (written 2026-11-30, after the result):** (1) **The block saved 0.37pp, and it saved it on one name.** ALL made +2.73%, better than three of the five booked names; AES did not move (+0.00%, four closes inside one cent). Shadow E carried 17.2% of dead weight where the booked book held PG (+1.92%) and SHW (+3.94%). The block on ALL cost money and the block on AES made more. The record of books that ignored fired lines is now three losses in three like-for-like weeks (1.41pp, 0.62pp, 0.37pp). (2) **A third receipt in the rule's direction, and too small to count: -0.00pp.** EIX (+1.78%) lost to all three of Marky's names, which is the direction the freeze assumes, but SHW, the other frozen name, was the best in the book (+3.94%), and the two cancel. Its own variable moved the way the rule assumes: HY OAS 352 -> 377 (wiki/canary-watch.md). (3) **Neither fired.** XLY's lowest close was $116.93 and XLB's $49.90; both funds closed the week over their 200-day averages. ORLY and SHW rose with their funds this time.

---

### Week of 2026-11-16 -- CORRECTED INPUTS: the first scan run used vote weights a week stale (operator ordering error); the corrected run changes one name (PEP -> FAST). Plus Cecil's column, a third observation

**Trigger:** the Monday session synced the local accuracy mirror (`StockApp/portfolio/history/`) before `tracker.py --close` had written `portfolio/history/2026-11-09.yaml`, so the scan's first run (08:28 ET) computed vote weights without last week's result: Cecil 35.6% / Ophelia 34.5% / Marky 29.9%, last Monday's weights to the decimal. The file was then copied and the scan re-run against a scratch copy of the state directory (the pipeline's own state was not scored twice; a control run without the file reproduced the first book exactly; the engines' proposals are identical in all three runs). Corrected weights: Cecil 37.2% / Ophelia 31.8% / Marky 31.0%. STEP 2 of the spec requires a shadow entry when the scan is re-run with corrected inputs; this is it. See reports/2026-11-16-report.md, Data Integrity Note 1.

**Booked (official, the corrected-input run):** ALL 21.0% / TDG 19.1% / COST 18.4% / AES 13.0% / FAST 11.2% / cash 17.3%.

**Shadow S (the first run's book, stale vote weights):** ALL 21.0% / COST 19.9% / TDG 18.5% / AES 13.0% / PEP 11.7% / cash 15.9% -- PEP (Ophelia #2) where the official book has FAST (Marky #2); COST 1.5 points heavier, TDG 0.6 lighter, 1.4 points less cash. The difference from the official book is what the ordering error would have cost or saved had it not been caught.

**Shadow A (Cecil's column applied to his own sleeve, third week -- ALL -> TROW):** TROW 21.0% / TDG 19.1% / COST 18.4% / AES 13.0% / FAST 11.2% / cash 17.3%. The column's live record is 1-1 (2026-11-02: TROW beat PGR by 4.22pp; 2026-11-09: ALL beat TROW by 7.17pp). By hand at a 5.154% 10-year: ALL 1.59% yield (356 bps under), 9.45x forward over 6.12x trailing; TROW 4.79% (36 bps under, 67 over the bill), 10.85x forward under 10.95x trailing.

**Overlap:** ALL, TDG, COST, AES (official and Shadow S); FAST (official and Shadow A); PEP (Shadow S only); TROW (Shadow A only).

**Resolution (scored 2026-11-23, date-pinned Mon 2026-11-16 close -> Fri 2026-11-20 close):** per-pick ALL -1.27% / TDG -6.81% / COST -1.04% / AES +0.54% / FAST -8.17%; the swaps PEP -4.02% and TROW -6.46%; sector lines XLF -6.20% (closes $58.18 / $57.07 / $56.42 / $55.58 / $54.57; **closed under $55.03 on Friday**), XLI -5.61% (closes $165.66 / $164.75 / $164.66 / $161.36 / $156.37; **closed under $165.44 on Tuesday**, the second session, under two names and 30.3% of the book), XLP -2.31% (closes $92.60 / $91.46 / $91.18 / $89.86 / $90.46; lowest close $89.86, 38 cents over $89.48; Thursday's low printed $89.29; not fired), XLU -3.24% (closes $44.12 / $43.42 / $43.55 / $43.01 / $42.69; **closed under $43.79 on Tuesday**); the 10Y closed 5.12 / 5.10 / 5.07 / 5.05 / 4.91 -- over 5.00% Monday to Thursday, under it Friday, never near 5.25%; SPY -6.78% ($739.95 -> $689.81). Official book on the same hold-to-Friday basis **-2.60%**; **Tracker-measured from validated Monday opens with the enforced stops: -1.80% vs SPY -7.98%, alpha +6.18%**, the -5% CORE stop firing on TDG (Thursday, filled at $1,157.63) and FAST (Friday, a gap open at $52.50), one of five green (AES). **Shadow S -2.14% (delta +0.46pp vs the official same-basis book)** -- the stale-weight book held PEP (-4.02%) where the corrected book held FAST (-8.17%), and was 1.4 points more invested. **Shadow A -3.69% (delta -1.09pp)** -- TROW -6.46% against ALL -1.27%, 5.19pp on 21.0% of the book. Both shadows are hold-to-Friday books with no stop; against the Tracker's stopped book (-1.80%) both lose. **Three questions, written before the answers are known:** (1) FAST against PEP: did the corrected vote weights put the better or the worse fifth name in the book? Whatever the answer, the corrected book is the one the procedure produces; the number is recorded so the error has a size. (2) TROW against ALL a third time: the tie-break week for a column that has never been built. (3) AES: does a stock that closed within two cents of $14.91 for five sessions move at all, and does the XLU line 25 cents under the fund fire while it does not?

**Answers (written 2026-11-23, after the result):** (1) **The worse one, on the hold-to-Friday basis: FAST -8.17% against PEP -4.02%, and the error would have saved 0.46pp.** The corrected book is still the one the procedure produces, and in the book as actually run the difference is smaller than it looks: FAST was stopped at -5.01% on Friday's gap open, so the fifth slot cost the official book about 0.56 points against PEP's 0.47 at its Shadow S weight. The error has a size and it is under half a point. (2) **The engine beat the column a second straight week: ALL -1.27% against TROW -6.46%, 5.19pp. The column's live record is 1-2.** Both names sit on XLF, which lost its line on Friday; the insurer held and the asset manager did not (BLK -9.9% the same week, wiki/financials.md). The column has no term for what an insurer's float does in a hike week or what a fund manager's fee base does in a liquidation. (3) **AES moved three ways it had not: the closes went $14.94 / $14.97 / $15.02 / $15.02 / $15.02, Wednesday's volume was 1,146% of its 20-day average, and the XLU line fired on Tuesday ($43.42) while the stock rose.** The line under AES was the sector's and the stock was not trading with the sector: +0.54% in a week XLU lost 3.24%. As a thesis exit at Tuesday's close the line would have cost 0.34pp of the position. The fired line stands as a re-entry block on the name for 2026-11-23.

---

### Week of 2026-11-09 -- Two written rules the Council has not adopted would have changed the book: Cecil's column (ALL -> TROW) and Ophelia's cut rule (her sleeve halved)

**Trigger:** the engine's book is booked to the tenth of a point -- ALL 21.2 / NEE 19.5 / UPS 18.4 / PGR 12.8 / D 11.9, 83.8% invested after the 15% floor, no cap raise, no trigger block, no promotion, no [sanity] DROP -- and two rules that exist on paper would have changed it. (1) **Cecil's yield-minus-10Y / forward-vs-trailing column**, described in five journal entries and still not built, run by hand in the report for a third week: it ranks his three names TROW, PGR, ALL -- the exact reverse of the engine's order -- and the engine's #1 (ALL: 1.69% yield, 317 bps under the 10-year; 9.0x forward over 5.8x trailing) fails the column by the widest margin of any name he has proposed since the column was written, at the top weight of the book, two sessions after a print the stock was sold 9.4% from its high on, in the group his own desk expects to be "cut first" if reinsurance pricing softens (wiki/financials.md Council Read). Last week the column had its first live receipt (TROW +2.97% beat PGR -1.25% by 4.22pp). (2) **Ophelia's cut rule**, written 2026-10-26 as a number for the owner ("a second HY-IG print at or over 250 halves my sleeve"), never adopted: HY-IG printed 250 on Oct 30 and 255 on Nov 5 (wiki/canary-watch.md Credit Spreads), its second and third observations. The Council applies adopted rules (her freeze, which binds nothing this week because there is no raise) and books the engine's book; both unadopted rules are measured here.

**The evidence going in:** Cecil's column 1-0 live (2026-11-02: the name that cleared it beat the name that failed it by 4.22pp inside his own sleeve). Ophelia's cut rule 0-0 (it has never fired before). Line concentration 2-1-1 (the engine's lines beat twice, lost once, pushed once); this week's book is on three lines (XLF 34.0% / XLU 31.4% / XLI 18.4%), the first three-line book since 2026-10-12, so the concentration question is not the one being measured.

**Booked (official, Tracker-measured):** ALL 21.2% / NEE 19.5% / UPS 18.4% / PGR 12.8% / D 11.9% / cash 16.2%.

**Shadow A (Cecil's column applied to his own sleeve -- ALL -> TROW):** TROW 21.2% / NEE 19.5% / UPS 18.4% / PGR 12.8% / D 11.9% / cash 16.2% -- ALL replaced at its weight by TROW (Cecil #3, score 91, conf 71.3; 10.97x forward under 11.11x trailing, 4.72% yield 14 bps under the 10-year and 72 over the bill -- the name nearest the column; last week's best Cecil name; $108.41, 3.0% over its 50D, RSI 57.2, reports Jan 29). The XLF line stays 34.0%, Cecil's sleeve stays 34.0%, no other sponsor's share moves: the one swap that measures the column and nothing else. If TROW beats ALL, the column has its second receipt and the engine's #1 has lost to the column's #1 two weeks running; if ALL beats TROW, the column is wrong about this tape a second time on the insurers.

**Shadow B (Ophelia's unadopted cut rule applied -- her sleeve halved):** ALL 21.2% / UPS 18.4% / PGR 12.8% / NEE 9.75% / D 5.95% / cash 31.9% -- 68.1% invested. **This breaches the owner's 20% cash cap and is not a bookable book;** it measures the rule alone, in the first week it would have fired, with the freed 15.7 points held as cash the way her journal wrote it. The difference from the official book is exactly what the cut rule costs or saves this week.

**Overlap:** NEE, UPS, PGR, D (all three books, at different weights in Shadow B); ALL (official and Shadow B); TROW (Shadow A only).

**Resolution (scored 2026-11-16, date-pinned Mon 2026-11-09 close -> Fri 2026-11-13 close):** per-pick ALL +5.46% / NEE -2.00% / UPS +1.30% / PGR +3.63% / D -0.85%; the swap TROW -1.71%; sector lines XLF +1.19% (closes $57.99 / $58.29 / $58.63 / $58.21 / $58.68; lowest close $57.99, $2.96 over $55.03 and $1.32 over the desk's $56.67 -- never tested), XLU +0.57% (closes $43.79 / $43.73 / $43.82 / $43.81 / $44.04; lowest close $43.73, $1.31 over $42.42; the high printed $44.14 and no close cleared $44.09), XLI -0.07% (closes $168.89 / $168.73 / $170.97 / $169.44 / $168.78; Monday's low $165.05 was the nearest print to $161.74, and every close was over $165.44 -- the thinnest line on the record was never within 4% on a close); **the 10Y closed over 5.00% on Thursday (5.103%) and Friday (5.154%)** after 4.864 / 4.983 on Monday and Tuesday (bonds closed Wednesday), so the reversal carried beside NEE and D fired on the fourth session; SPY +0.22% ($752.69 -> $754.37). Official book on the same basis **+1.37%** (Tracker-measured from validated Monday opens: **+0.91%** vs SPY +1.67%, alpha -0.76%, three of five green, no CORE stop fired). **Shadow A -0.15% (delta -1.52pp vs the official same-basis book)** -- the column's sleeve lost to the engine's by the whole gap between the two names: ALL +5.46% against TROW -1.71%, 7.17pp on 21.2% of the book. **Shadow B +1.62% (delta +0.25pp)** -- the cut rule, in the first week it would have fired, saved a quarter of a point: the 15.7 points it would have moved to cash came out of NEE (-2.00%) and D (-0.85%), the only two red names in the book. **Three questions, written before the answers are known:** (1) Does the column beat the engine inside Cecil's sleeve a second time? TROW against ALL, same weight, same line: if the asset manager at 11x with a yield a hair under the Treasury beats the insurer at 5.8x trailing with a yield 317 bps under it, the engine's value screen has lost to the carry test on consecutive weeks and the column should be built before the next entry is written. (2) Does the cut rule earn its first receipt in the direction it was built for? Her two names are the two names in the book that trade the 10Y's fear bid most directly, and CPI lands Tuesday: a hot core takes the bid and the rule saved money; a cool core keeps it and the rule cost money. Either way the owner has a number. (3) Does the thinnest line on the record (XLI $161.74, 0.6% under UPS) fire, and if it does, does UPS fall with the fund? The desk is flat in the fund and neutral-positive on parcels; the name that clears Cecil's column is Marky's; if XLI closes under $161.74 and UPS holds, the line was the wrong line for a parcel carrier and the Council learns what it learned about the insurers; if both fall, the re-entry block earned its keep.

**Answers (written 2026-11-16, after the result):** (1) **No. The engine beat the column inside Cecil's sleeve, by 7.17pp, and the column's live record goes to 1-1.** ALL, the name that fails the column by the most, was the best name in the book (+4.29% Tracker, +5.46% on the Monday-close basis, a higher close every session from Monday's $253.79); TROW, the name nearest the column, lost 1.71% and finished under its Monday close. The verdict sentence written before the result applies as written: the column was wrong about this tape on the insurers, in the week XLF made a sixth straight weekly gain with sixteen of seventeen names up (wiki/financials.md). One receipt each way is not evidence for building the column or for dropping it; it is evidence that one week decides nothing. (2) **Yes, the first receipt, in the direction the rule was built for, worth 0.25pp.** A hot core CPI on Tuesday (+0.3%) took the 10Y from 4.864% to 5.154% and her two wires were the two red names in the book (sleeve -1.57% weighted on the Monday-close basis, -2.60% from the opens) while the fund itself rose 0.57%: the names fell with the rate and with the Virginia staff's recommendation to deny NEE-D as proposed on the tape (wiki/synthesis.md Section 5), while the fund did not. The credit number the rule keys on went the other way in the same week (HY-IG 255 -> 231, HY OAS 348 -> 320, wiki/canary-watch.md), so the rule was right about the sleeve for a reason other than its own trigger; the owner has one receipt and that caveat beside it. Shadow B is still not a bookable book under the cap. (3) **The line did not fire and was not approached.** XLI gapped over $165.44 on Monday and closed the week $168.78; UPS made +2.40% (Tracker). The desk that was flat the fund took a starter third on the week's closes (wiki/industrials.md Marky Setup Assessment). Nothing was learned about the line; the sign clause Marky wrote against the UPS signal day would have kept a +2.40% name on the watchlist, and he said before the result that he keeps the clause anyway.

---

### Week of 2026-11-02 -- ONE LINE UNDER FOUR NAMES (XLF 63.1%) booked as the engine proposed; Ophelia's freeze rule changes a size for the first time

**Trigger:** two Council decisions, one by rule and one by doctrine. (1) The pipeline's cap raise (76.9% -> 80.0%, factor 1.0403 on every name) is the first since 2026-10-12, and Ophelia's provisional rule (adopted that day: a fired falsifier -- HY OAS through 300, now 326 -- freezes her sleeve at engine weights and takes none of a raise) applies for the first time to a week with a raise. SPGI and AON stay at 16.3% / 10.7%; the 3.1 points go to PGR, LIN and TROW in proportion (factor 1.0604). (2) The engine's book puts four financials on the XLF line -- PGR 19.4 / TROW 16.7 / SPGI 16.3 / AON 10.7 = **63.1% of the book** on one line, the most on the record (47.9% last week) -- and one name (LIN 16.9%) on XLB. Ophelia's financials desk wrote the upgrade the book follows and, in the same paragraph, "if that is the next shoe, financials are not a shelter; they are the next stop" (wiki/financials.md). No STEP 2 check fails; the Council has no rule that turns one line into two and declined to write one on Monday morning. Both decisions are measured here.

**The evidence going in:** line concentration 2-1 in favour of booking the engine's lines (2026-09-28 raise beat; 2026-10-05 promotions lost; 2026-10-26 Shadow B lost by 0.28pp). Ophelia's freeze rule 1-0 (+0.11pp, 2026-10-12). The XLF-line distinction (name's risk vs the fund's) 1-0 live, 3-3 in shadow.

**Booked (official, Tracker-measured):** PGR 19.4% / LIN 16.9% / TROW 16.7% / SPGI 16.3% / AON 10.7% / cash 20.0%.

**Shadow A (two lines made three -- TROW -> MDT):** PGR 19.4% / LIN 16.9% / MDT 16.7% / SPGI 16.3% / AON 10.7% / cash 20.0% -- TROW (the weakest-evidenced position on the tape: under its 50D and 12-week MA, -2.6% on 170% volume the day after its print, in no wiki -- and by Cecil's own column the one name in the book that clears the 10-year) replaced by MDT (Marky #3, conf 77.0, the only proposal this week on a line the book does not carry; XLV $181.30 two closes / $177.07 one, wiki/healthcare.md; Rule 1 by the number 28% against a distorted 20-day average, noted) at the same weight. The XLF line goes from 63.1% to 46.4%. If Shadow A beats the official book by more than TROW's own return explains, the line concentration cost money and the Council owes itself a rule; if it loses, the evidence goes to 3-1.

**Shadow B (the pipeline's own book -- Ophelia's freeze not applied):** PGR 19.0% / SPGI 17.0% / LIN 16.6% / TROW 16.4% / AON 11.1% / cash 20.0%. The difference from the official book is exactly what the freeze rule costs or saves this week: 0.7 points off her two names, 0.4 / 0.3 / 0.3 onto PGR / LIN / TROW.

**Overlap:** PGR, LIN, SPGI, AON (all three books); TROW (official and Shadow B); MDT (Shadow A only).

**Resolution (scored 2026-11-09, date-pinned Mon 2026-11-02 close -> Fri 2026-11-06 close):** per-pick PGR -2.63% / LIN -0.86% / TROW +2.42% / SPGI -1.55% / AON +0.43%; the swap MDT +2.53%; sector lines XLF -0.69% (closed $59.20 on Wednesday, the highest close on its two-year bars, then $57.50 / $57.16 on the Thursday rout and Friday; lowest close $57.16, $2.13 over $55.03 and $1.41 over the desk's $55.75 -- the line was never within 3.7%), XLB -3.20% (closes $53.67 / $52.59 / $53.90 / $52.33 / **$51.95** -- Friday's close 74 cents, 1.4%, over LIN's $51.21 line, the nearest a booked line has come to firing without firing on the record), XLV +0.11% (lowest close $184.02 Tuesday, $2.72 over $181.30); SPY -2.24% ($752.10 -> $735.29; Thursday -4.4% to $733.00). Official book on the same basis **-0.46%** (Tracker-measured from validated Monday opens: **+0.50%** vs SPY -3.18%, alpha +3.68%, three of five green, no CORE stop fired in the first week the stop was live). **Shadow A -0.44% (delta +0.02pp vs the official same-basis book)** -- a push: the whole difference is MDT's +2.53% against TROW's +2.42% on 16.7% of the book (0.11pp x 0.167 = 0.02pp), and the line the swap was built to diversify away from never fired, so the question it was written for got no reading; the evidence on line concentration goes to **2-1-1** (one push), not 3-1 and not 2-2. **Shadow B -0.46% (delta -0.003pp)** -- the unfrozen book lost to the frozen one by a third of a basis point: Ophelia's two names made -0.77% weighted (SPGI -1.55 / AON +0.43) and the three names that took her 3.1 points made -0.47% (PGR -2.63 / LIN -0.86 / TROW +2.42), so the freeze moved weight from the worse sleeve to the less-bad one by the smallest margin the rule has produced; **the freeze rule's record goes to 2-0 by sign, with the second receipt worth 0.003pp.** **Three questions, written before the answers are known:** (1) Does one line under 63.1% of the book cost money? Four insurers report on it inside the week (AIG, PRU Tue; ALL, MET Wed), the SLOOS and Friday's OAS land on it Monday, and HY OAS 340 ends the sponsor's own upgrade: if $55.03 goes, four legs go in one evening and the book-level amendment in exit-shadow.md gets the reading it was written for. (2) Does TROW -- the name that clears Cecil's Treasury column and fails Marky's tape -- beat MDT, the name on the line the book does not carry? Cecil's column has its first live receipt either way. (3) Does the freeze rule earn its second observation in the direction it was built for? Her two names are the two most extended in the book (SPGI RSI 77.3, +20.8% in four weeks; AON +19.4%); if they lead, the rule cost money for the first time; if they lag, the rule saved money a second time and the owner has two receipts to rule on.

**Answers (written 2026-11-09, after the result):** (1) **No reading.** XLF never closed within $2.13 of $55.03; it made a two-year closing high ($59.20) on Wednesday's post-election rally and gave back 3.4% on Thursday's 4.4% S&P day, closing the week over every line the desk had drawn (wiki/financials.md Technical Levels: the first warning is now a close under $56.67, which Friday's low tested to within 3 cents). The four names on the line did not move as one line: they ranged from PGR -2.63% to TROW +2.42% on the Monday-close basis, a 5.05pp spread inside one sector fund that itself fell 0.69%; the 63.1% sleeve made -0.50% weighted, the one name off the line (LIN) made -0.86%. So the book-level amendment got no test in either direction, and the concentration cost nothing measurable, which is a different sentence from 'the concentration was safe.' Of the four insurers that reported on the line, the two that were in the book a week ago are the two the blackout kept out: **AIG -5.64%** on its Tuesday print (the worst name on the board, under its own -5% line on Friday's close) and **ALL -3.48%**; the drop that cost money last week (GILD) saved it this week (rejections.md). (2) **A push that Cecil's column wins anyway.** MDT +2.53% beat TROW +2.42% by 0.11pp, so Shadow A beat the book by exactly TROW's own return explains, no more: the line was not the reason. But inside Cecil's sleeve the column had its first live receipt and it was clean: **TROW, the one name in the book that clears the 10-year (+5 bps), was the best Cecil name and the second-best in the book (+2.97% Tracker); PGR, the insurer that fails the column by 68 bps with its forward multiple over its trailing, was the worst name in the book (-1.25% Tracker, -2.63% Monday-close basis), and his desk had said 'I stay out' of it for two weeks running.** The name the tape called weakest-evidenced (under its 50D, sold on volume after its print) rallied 8.6% intraweek to $114.38 on Thursday before giving half back. One observation, in the column's favour, on the week the column was run by hand for the second time and still not built. (3) **The second receipt, in the direction it was built for, worth almost nothing.** Her two names lagged the three that took the raise (-0.77% vs -0.47% weighted), so the freeze saved money a second time -- by 0.003pp. The rule is 2-0 by sign; the owner has two receipts, one worth 0.11pp and one worth a third of a basis point. What the week did decide about her sleeve was not the freeze but the invalidation carried beside it: **HY OAS printed 3.44% for Friday Oct 30 (posted Monday) and 3.48% on Thursday Nov 5 -- the 340 line that 'ends the upgrade' fired on the first print of the week, and her desk has ended it: 'Back to neutral on the fund' (wiki/financials.md Ophelia Verdict).** As an exit it would have saved 1.55pp on SPGI (Monday close $475.17 vs Friday $467.80) and cost 0.43pp on AON ($333.38 vs $334.81); the thesis leg is a re-entry block, not an exit, so the book did neither, and the block bears on this Monday's booking, not last week's.

---

### Week of 2026-10-26 -- ALL BOOKED under the distinction recorded 2026-10-19 (XLF 50D retired as its line, 8 cents away); the two-line book (XLF 47.9% / XLP 34.5%) booked as the engine proposed

**Trigger:** two Council rulings that could have gone the other way, neither forced by a failed check. (1) The engine's #1 consensus pick **ALL** (Cecil, 20.5%) came back after five straight weeks blocked on XLF's 50D; XLF closed $55.90 against a 50D of $55.98 (wiki/financials.md), so the old line blocks it a sixth time by 8 cents. The Council applied the test it wrote down on 2026-10-19, before this proposal existed -- "a sector line blocks a name when the name's own risk is the sector's; ALL and HIG rose with the insurers while the banks sat, two weeks running" -- found the same split a third week (payments, insurers and regionals up; the money centers down, BAC at a May low), ruled ALL's risk the insurer's and not the fund's, and booked it with the financials desk's own sector stop ($55.03, "a close under $55.03 (this week's low) takes the second add off") as its line. The 50D was not lowered; it is named in the report. (2) The engine's book puts three P&C insurers on the XLF line (ALL 20.5 / AIG 15.0 / PGR 12.4 = 47.9%) and two staples on the XLP line (COST 19.0 / MNST 15.5 = 34.5%) -- the fewest lines on the record under the most weight. Cecil's own financials desk wrote "The insurance trade is now priced on momentum, not on the numbers, and I stay out of adding there." No STEP 2 check fails; the Council has no rule that turns two lines into three and declined to write one on Monday morning. Both decisions are measured here.

**The block's record going in:** 3-2, the two losses consecutive (2.02pp and 2.78pp against the engine book). The concentration evidence going in: 1-1 (2026-09-28 raise beat; 2026-10-05 promotions lost to the raise).

**Booked (official, Tracker-measured):** ALL 20.5% / COST 19.0% / MNST 15.5% / AIG 15.0% / PGR 12.4% / cash 17.6% -- the engine's book, weight for weight, after the pipeline's 15% cash floor.

**Shadow A (the strict XLF 50D block, as applied 2026-09-14 through 2026-10-12):** UNH 20.5% / COST 19.0% / MNST 15.5% / AIG 15.0% / PGR 12.4% / cash 17.6% -- ALL blocked, UNH (Marky #3, conf 80.4, the highest-confidence unbooked name; passes its XLV line, $176.60 two closes / $175.27 one, 1.5% and 2.2% headroom) promoted into the slot at the slot's weight. If Shadow A beats the official book, the distinction cost money the first week it was applied and the block's shadow record goes to 4-2.

**Shadow B (the two-line book made three):** ALL 20.5% / COST 19.0% / MNST 15.5% / UNH 15.0% / PGR 12.4% / cash 17.6% -- AIG (the third name on the XLF line and the weakest-evidenced position: template rationale, in no wiki, Rule 1 at 90% on the day) replaced by UNH on the XLV line at the same weight. If Shadow B beats the official book by more than AIG's own return explains, line concentration cost money and the Council owes itself a rule.

**Overlap:** COST, MNST, PGR (all three books); ALL (official and Shadow B); AIG (official and Shadow A); UNH (both shadows).

**Resolution (scored 2026-11-02, date-pinned Mon 2026-10-26 close -> Fri 2026-10-30 close):** per-pick ALL +1.53% / COST +0.71% / MNST +1.94% / AIG +0.95% / PGR +0.89%; the promotion UNH -0.91%; sector lines XLF +0.87% (closed $55.88 on Tuesday, 10 cents under the retired 50D $55.98, and never within 85 cents of the $55.03 line; Thursday $56.94 was the breakout the desk wanted), XLP +1.66% (lowest close $86.84 Wednesday, 78 cents over $86.06), XLV +3.12% (lowest close $179.18, never near $176.60; three closes under the healthcare desk's new $181.30 warning Mon-Wed); SPY -1.26%. Official book on the same basis **+1.00%** (Tracker-measured from validated Monday opens: **+1.24%** vs SPY -0.86%, alpha +2.10%, five of five green). **Shadow A +0.50% (delta -0.50pp vs the official same-basis book)** -- the strict 50D block would have cost money the first week the distinction was applied; the block's shadow record goes to **3-3**, three losses in a row. **Shadow B +0.72% (delta -0.28pp)** -- the two-line book beat the three-line book; AIG (+0.95%) beat UNH (-0.91%) by 1.86pp, so the concentration cost nothing this week and the evidence on line concentration goes to 2-1 in favour of booking the engine's lines. **Three questions, written before the answers are known:** (1) Does ALL beat UNH? The distinction says an insurer's week is decided by the insurers (V Tue, MA Thu, the FOMC under all of it), not by the banks that hold the fund under its 50D; if XLF closes under $55.98 again and ALL rises anyway, the old line was the wrong line for a third straight scoring. (2) Does the XLF line fire under three names at once, and if it does, do the three names fall with it? The exit-shadow amendment (a line under two or more names is a book-level event) is on trial here in the direction it was written for. (3) Does AIG, the position the Council could name nothing for except the number, hold its own against the name with the widest target gap on the healthcare page? Marky's Rule 1 needs this observation more than it needs another new-high case.

**Answers (written 2026-11-02, after the result):** (1) **Yes, ALL beat UNH, by 2.44pp,** and the fund closed under $55.98 again on Tuesday ($55.88) while ALL finished the week +1.53% from Monday's close and +1.91% from the open. That is the third straight scoring in which the insurer rose while the fund sat under or around the line the banks hold, and the first in which the Council booked on that reading rather than measuring it in shadow. The old line was the wrong line for this name a third time; the distinction stands, and its first live test paid 0.50pp of the book. (2) **No, the XLF line did not fire** -- the fund never closed within 85 cents of $55.03, and on Thursday it printed the $56.94 breakout the desk had asked for -- so the book-level amendment was not tested in either direction. The three insurers rose 0.89% to 1.53% while XLF rose 0.87%: the names and the fund moved together this week, up. (3) **AIG held its own and more:** +0.95% against UNH's -0.91% (UNH gave back 2.7% in a week with no news of its own, wiki/healthcare.md "Managed care -- the other side"), on a path that touched -2.80% on Tuesday, the deepest low in the book, and recovered. Marky's Rule 1 observation: the 90%-volume breakout that his rewritten rule would have put on the watchlist beat the 89%-volume breakout it would also have put there, and both would have been watched rather than booked. The rule as rewritten (any breakout, breakout-day volume) would have kept AIG out of a week it made +0.95%. One observation, written down against the rule, the way Marky wrote the RSI ceiling's first test against itself.

---

### Week of 2026-10-12 -- TRIGGER BLOCK: ALL + HIG (XLF 50D, fifth week) and TROW; CASH CAP met by PROMOTION (JCI, BIIB) with Ophelia's sleeve FROZEN under her own rule

**Trigger:** The booking trigger check fired on the engine's #1 consensus pick **ALL** (Cecil, 21.1%) for the fifth straight week and on **HIG** (Cecil, 12.9%) for the third -- XLF $54.73 (macro/facts.json) vs its 50D $56.39 (wiki/synthesis.md Section 5 XLF row; wiki/financials.md "2.9% under its 50-day"), the one line the Council ruled both names share. Promotion candidate **TROW** (Cecil #3) blocked on the same fund line for a second week (under its own 50D $108.60, fetched; no wiki coverage; wiki/synthesis.md Section 4 "Do nothing before the dated receipt" -- the bank prints of Oct 13). **HPE** (Ophelia #3, conf 64.0) declined as a third name on the XLK line inside the AI-funding wire. That left ZS / HCA / FTNT at 46.6%.

**The block's record going in:** 3-1. Last week was the first time the blocked names beat the book (ALL +2.10%, HIG +2.30% vs -1.17% same basis). Cecil asked that the line be re-read against the Oct 13 receipts rather than lowered; the Council scheduled that re-read for next session and blocked this week.

**What the handling did:** promoted **JCI** (Marky #3 by rank, conf 75.2 -- the highest confidence of any unbooked name; passes XLI $166.18; Rule 1 checked by the number, volume 12% under its 20-day average, ruled a flat-volume continuation and not a fading-volume breakout) and **BIIB** (Marky #2, conf 63.7; passes XLV $165.00; chosen over HPE on line concentration), each at Marky's weakest booked weight scaled by relative confidence (16.2% and 13.8%), taking the book to 76.6%. Then **Ophelia's proposed rule** (journal 2026-10-05: a fired falsifier -- HY OAS through 300, still 315 -- freezes her sleeve at engine weights and takes none of the cash-cap raise) was accepted provisionally: ZS and FTNT stay at 19.3% / 12.4%, and the 3.4 points to 80.0% went to Marky's three names in proportion (factor 1.0757).

**Booked (official, Tracker-measured):** ZS 19.3% / JCI 17.5% / HCA 16.0% / BIIB 14.8% / FTNT 12.4% / cash 20.0%.

**Shadow A (the engine's unconstrained book):** ALL 21.1% / ZS 19.3% / HCA 14.9% / HIG 12.9% / FTNT 12.4% / cash 19.4% -- the pipeline's post-cash-floor consensus book with no booking trigger check.

**Shadow B (Ophelia's rule rejected -- all five raised together to the cap):** ZS 20.2% / JCI 17.0% / HCA 15.6% / BIIB 14.3% / FTNT 12.9% / cash 20.0% (factor 1.0444 on the 76.6% post-promotion book). If the owner rejects the rule before the post-open booking, these are the official weights and this shadow becomes the booked book.

**Overlap:** ZS, HCA, FTNT (all three books); JCI and BIIB (official and Shadow B).

**Resolution (scored 2026-10-19, date-pinned Mon 2026-10-12 close -> Fri 2026-10-16 close):** per-pick ZS -8.15% / JCI -6.40% / HCA +0.05% / BIIB +1.41% / FTNT -12.34%; blocked and declined names ALL +6.57% / HIG +3.79% / TROW -2.90% / HPE -21.61%; sector lines XLF +0.85% (closed $55.52, still under the 50D), XLI -0.82% (never closed under $166.18), XLV +2.74%, XLK -6.56% (closed under $196.48 on Monday, the first session), SMH -8.66%; SPY -1.91%. Official book on the same basis **-4.00%** (Tracker-measured from Monday opens: **-5.16%** vs SPY -1.99%, alpha -3.17%, the worst week on the record). **Shadow A -1.22% (delta +2.78pp vs the official same-basis book)** -- the block cost the book for a second straight week, and by more. **Shadow B -4.12% (delta -0.11pp)** -- Ophelia's rule saved money the week after it was adopted (her sleeve -3.10pp of book at engine weights vs -3.24pp raised; Marky's -0.90pp vs -0.88pp). **Three questions, written before the answers are known:** (1) Fifth week of the XLF block, now with the Tuesday receipts inside the week: if ALL and HIG beat the book again, the block's record goes to 3-2 and the re-read scheduled for Oct 19 has its evidence; if the bank prints send XLF back under $53.30, the block saved the book a fifth time and the 50D was the right line all along. (2) Ophelia's rule: it moved 1.4 points of the book from her two names to Marky's three. Shadow B measures exactly that. If her sleeve beats Marky's, the rule cost money the week it was adopted -- which is allowed, because the rule is about consequence for a stated doubt, not about forecasting -- but the number should be written down. (3) HPE vs BIIB: the concentration tiebreak. If HPE beats BIIB by more than the XLK line's 1.2% headroom was worth, the Council paid for diversification it did not need; if XLK closes under $196.48 this week, the third name on the line would have fired with the other two.

**Answers (written 2026-10-19, after the result):** (1) Yes, again, and by more: ALL +6.57% and HIG +3.79% beat the book by 10.6 and 7.8 points on the same basis, and both beat XLF (+0.85%). The block's record is **3-2**, the two losses consecutive. The line did not clear -- XLF closed $55.52, $0.64 under the 50D ($56.16, wiki/financials.md), Friday's high 13 cents short -- and the receipts split (GS beat by ~30%, JPM missed and raised NII guidance, BAC missed with a $1.2B penalty; the two-bank provision trigger was not confirmed, #167). The bounce was payments and insurance again while three of the brokers and banks sat under RSI 30. The Council's re-read (reports/2026-10-19-report.md, Dissonance #1) keeps the line as Cecil's own re-entry standard and writes the record against it: two insurers rose with their group while the fund stayed under a line the banks hold down. The engine did not propose any financial this week, so nothing was at stake in the booking. (2) The rule did not cost money; it saved 0.11pp. Ophelia's two names were the worst in the book (ZS -8.15%, FTNT -12.34% on this basis), so every point moved off her sleeve to Marky's three (JCI -6.40%, HCA +0.05%, BIIB +1.41%) helped. The number is written: 1-0 for the rule, with the caveat that it was tested in the direction it was built for. (3) HPE -21.61% against BIIB +1.41%: the concentration tiebreak saved 23.0 points of the position, the largest single counterfactual on this file. XLK closed under $196.48 on Monday ($196.36), so the third name on the line would have fired with the other two on day one; the line's 1.2% headroom was worth exactly one session.

---

### Week of 2026-10-05 -- TRIGGER BLOCK: ALL + HIG (XLF 50D, fourth week) and TROW; CASH CAP met by PROMOTION (NDSN, LRCX) instead of raising three survivors

**Trigger:** The booking trigger check fired on the engine's #1 consensus pick **ALL** (Cecil, 21.0%) for the fourth straight week and on **HIG** (Cecil, 13.0%) for the second -- XLF $53.49 (macro/facts.json) vs its 50D $56.65 (wiki/financials.md), the one line the Council ruled both names share. Promotion candidate **TROW** (Cecil #3) blocked on the same fund line (a third financial, under its own 50D, no wiki coverage; wiki/synthesis.md Section 4 "Do nothing before the dated receipt" -- Oct 13). **APH** (Marky, conf 78.7) declined on Marky's own Rule 1 (engine rationale: "breakout with volume fading"). That left SNPS / JCI / AMAT at 47.3%.

**What changed in the handling:** on 2026-09-21 and 2026-09-28 the Council refused promotions that would share a booked name's sector line and raised the survivors to the cap instead. This week it promoted **NDSN** (Marky #3, shares JCI's XLI $166.18 line) and **LRCX** (Ophelia #3, shares AMAT's SMH $609.66 line), both passing their trigger checks, at their sponsor's weakest booked weight scaled by relative confidence (13.4% and 11.75%), then raised all five in proportion to 80.0% with the pipeline's own `apply_cash_cap`. Reasons, recorded before the result: STEP 2 check 8 says promote first and raise only "when no candidate is left"; raising three names puts the same weight on the same lines with fewer names; and last week's rejection backfill showed the correlation exclusion did not measure what it claimed (QCOM -1.39% while SMH rose +5.10%).

**Booked (official, Tracker-measured):** SNPS 21.3% / JCI 17.3% / NDSN 14.8% / AMAT 13.6% / LRCX 13.0% / cash 20.0%.

**Shadow A (the engine's unconstrained book):** ALL 21.0% / SNPS 19.3% / JCI 15.7% / HIG 13.0% / AMAT 12.3% / cash 18.7% -- the pipeline's post-cash-floor consensus book with no booking trigger check.

**Shadow B (last week's rule -- no correlated promotions, three survivors raised to the cap):** JCI 30.0% / SNPS 29.5% / AMAT 20.5% / cash 20.0% (computed with `apply_cash_cap`; JCI stops at the per-name maximum).

**Overlap:** SNPS, JCI, AMAT (all three books).

**Resolution (scored 2026-10-12, date-pinned Mon 2026-10-05 close -> Fri 2026-10-09 close):** per-pick SNPS +4.41% / JCI +0.38% / NDSN -1.87% / AMAT -6.50% / LRCX -7.80%; blocked and declined names ALL +2.10% / HIG +2.30% / TROW +1.18% / APH -0.03%; sector lines XLF +1.58%, XLI -0.50%, SMH -4.82% (closed under $609.66 Thursday), XLK -1.07%; SPY +0.48%. Official book on the same basis **-1.17%** (Tracker-measured from Monday opens: **-1.36%** vs SPY +1.15%, alpha -2.51%). **Shadow A +0.85% (delta +2.02pp vs the official same-basis book)** -- the two blocked financials were the only names in it besides SNPS that rose. **Shadow B +0.08% (delta +1.25pp)**. The block cost the book for the first time in four scorings, and so did the promotion. **Two questions, written before the answers are known:** (1) Fourth week of the XLF block, into the week BEFORE the bank prints: if ALL and HIG both beat the book, is that the oversold snap-back the synthesis names as the board's biggest opportunity arriving a week early, and should the line be re-read on Oct 13 rather than on a 50D that is $3.16 away? (2) Promotion vs concentration: does the five-name book beat or trail Shadow B? If NDSN and LRCX simply track JCI and AMAT, the promotions bought diversification of name risk at no cost; if they lag their line-mates, the old exclusion was protecting the book for the wrong stated reason again.

**Answers (written 2026-10-12, after the result):** (1) Yes -- ALL +2.10% and HIG +2.30% both beat the book and both beat XLF (+1.58%). But the line did not clear: XLF closed $54.73, still $1.66 under the 50D ($56.39, wiki/financials.md), and the bounce came from payments and insurance (V/MA at records, PGR/CB), HIG's own group, while the money centers sat. That is the snap-back arriving in the wrong names a week early. The receipts land Tuesday 2026-10-13; the Council re-reads the line this session against them rather than lowering it (see reports/2026-10-12-report.md). (2) The five-name book trailed Shadow B by 1.25pp. Both promotions lagged their line-mates -- NDSN -1.87% vs JCI +0.38% (2.25pp), LRCX -7.80% vs AMAT -6.50% (1.30pp) -- and the two equipment names went down the same hole when SMH broke $609.66 on Thursday. The correlation exclusion that was "right for the wrong reason" on 2026-09-28 would have been right for its stated reason on 2026-10-05. One week each way: the STEP 2 rule (promote first, raise only when no candidate is left) stays as written, and the evidence is 1-1.

---

### Week of 2026-09-28 -- TRIGGER BLOCK: ALL + HIG (XLF 50D) and VICI (XLRE trapdoor); CASH CAP raises three survivors to 80%

**Trigger:** The booking trigger check fired on the engine's #1 consensus pick **ALL** (Cecil, 24.7%) for the second straight week -- XLF $54.84 vs its 50D $57.08 (wiki/financials.md), Cecil's own re-entry line $57.18 -- and on **HIG** (Cecil, 15.3%), whose booked curve trigger (+111 bps, intact) the 2026-09-21 council scorecard had already called mis-specified ("HIG's intact trigger did not measure the risk that hurt it"). HIG lost -5.66% last week and fired the first CORE shadow stop in the log; the Council replaced its line BEFORE booking with the one that measured the risk -- the XLF 50D it shares with ALL as one carry thesis -- and that line is violated. Promotion candidate **VICI** blocked on XLRE's trapdoor ($41.56 < $42.50; 200D $43.19, wiki/real-estate.md). **TMO** (Marky, conf 80.3) declined as a chase (wiki/healthcare.md "don't chase RSI-70s tools (TMO)"); **QCOM** / **TEL** not promoted (share AMD's SMH / AAPL's XLK lines). With no candidate left, the owner's CASH CAP (commit e72d8af) raised the survivors in proportion to 80% via the pipeline's own `apply_cash_cap`.

**Booked (official, Tracker-measured):** AAPL 30.0% / META 29.4% / AMD 20.6% / cash 20.0%.

**Shadow A (the engine's unconstrained book):** ALL 24.7% / META 23.1% / AAPL 18.0% / HIG 15.3% / AMD 14.6% / cash 4.3% -- no booking trigger check, no cash floor (the floor did not fire in the pipeline: facts.json's fed_stance "Hike" is not in HAWKISH_STANCES -- a defect recorded in the report's Data Integrity Note 3).

**Shadow B (the survivors at engine weight, no cap -- last week's rule):** META 23.1% / AAPL 18.0% / AMD 14.6% / cash 44.3%.

**Overlap:** AAPL, META, AMD (all three books).

**Resolution:** Counterfactual computed Monday 2026-10-05, date-pinned Mon 2026-09-28 close -> Fri 2026-10-02 close (yfinance daily bars, unadjusted closes): ALL $227.55 -> $223.74 = **-1.67%**, HIG $126.04 -> $126.05 = **+0.01%**, META $715.62 -> $728.08 = +1.74%, AAPL $338.40 -> $333.69 = -1.39%, AMD $607.87 -> $633.91 = +4.28% (VICI, the blocked promotion, $23.19 -> $22.65 = -2.33%). Shadow A (ALL 24.7 / META 23.1 / AAPL 18.0 / HIG 15.3 / AMD 14.6) = **+0.36%**; Shadow B (META 23.1 / AAPL 18.0 / AMD 14.6) = **+0.78%**; official book on the same Monday-close basis (AAPL 30.0 / META 29.4 / AMD 20.6) = **+0.98%**; SPY same basis +0.53%. Delta vs Shadow A **-0.62pp -- THE BLOCK PROTECTED THE BOOK for the third straight week**; delta vs Shadow B -0.20pp. **Read the basis before the sign:** the Tracker, on Monday-OPEN entries, booked **-1.15%** vs SPY +0.17% (alpha -1.32%) -- the whole loss was Monday's session (META -4.6% and AMD -2.7% open-to-close on day one), which a Monday-close counterfactual does not see. On the open basis the cap's extra 35.7 points of exposure cost money, it did not earn it (Shadow B's smaller sleeve would have lost less in absolute terms on the same opens). **Answers:** (1) ALL lost again (-1.67%, XLF $54.19 -> $53.49, a third week below the 50D) and HIG was flat (+0.01%). Neither beat the book on this basis, so neither block is the one to re-examine; the XLF 50D line said no three times and was right to on ALL three times. HIG's re-specified line cost nothing. (2) The cash cap's first full week is a split verdict that depends on the entry basis: +0.20pp for the cap from Monday's close, a larger loss from Monday's open. One week, one gate, no conclusion -- recorded so the second week can be read against it. **The two questions as written on 2026-09-28, before the answers were known:** **Two questions, written before the answers are known:** (1) Does re-blocking ALL -- and now HIG on the replaced line -- keep protecting the book, or has the XLF 50D become a line that only ever says no? If ALL and HIG both beat the book this week, the second block (HIG's re-specified trigger) is the one to re-examine first. (2) The cash cap's first full week: Shadow B holds 44.3% cash into PCE + Micron + NFP; the booked book holds 20%. The difference between them is the price, or the payoff, of the owner's rule in a single-gate week.

---

### Week of 2026-09-21 -- TRIGGER BLOCK: ALL + DE Dropped at Booking (their own invalidations fired the week before), VICI Blocked as a Promotion

**Trigger:** The booking trigger check (the DOW rule) fired on the engine's #1 consensus pick **ALL** (Cecil, 24.3%) and #5 **DE** (Marky, 14.0%). Both were booked 2026-09-14 with explicit invalidation lines, and both lines FIRED on Friday 2026-09-18 (exit-shadow.md, week of 2026-09-14): ALL's XLF weekly close below the 50D (XLF $55.86 vs the 50D now $57.18, wiki/financials.md), DE's XLI weekly close below the 200D (XLI $169.75 vs $171.14, wiki/industrials.md "tripwire fired"). Unchanged theses carry unchanged triggers, and both triggers are violated at booking. Cecil's promotion candidate **VICI** was run against the gate first (his Entry #008 commitment) and fails XLRE's first 2026 weekly close below its 200D ($42.53 vs $42.78, wiki/real-estate.md). PSX (Marky #3) passed its trigger but was declined as crowded (RSI 83.0, 8.4% above target) -- not a trigger block, recorded here because it also shaped the book.

**Booked (official, Tracker-measured):** XOM 19.7% / AMD 16.8% / HIG 15.7% / cash 47.8%.

**Shadow (what the unconstrained engine book would have been):** ALL 24.3% / XOM 19.7% / AMD 16.8% / HIG 15.7% / DE 14.0% / cash 9.5% -- the pipeline's post-risk-control consensus book with no booking trigger check applied (note: 90.5% invested would itself have failed the <= 90% cash floor by 0.5pp).

**Overlap:** XOM, AMD, HIG.

**Divergence detail:** The blocked 38.3% was not renormalized into the survivors and no promotion was booked -- every remaining candidate was either trigger-blocked (VICI), crowded (PSX), or correlated with an existing position's invalidation (INTC, QCOM on AMD's SMH line). A deliberate refusal is recorded: ALL could have been re-booked on the $55.00-$55.44 XLF shelf ("the shelf that held the credit scare", wiki/financials.md), which XLF still sits above. That is choosing the line that lets the trade live after the real line broke -- refused as trigger-shopping, the same ruling as the XLU $42.23 level on 2026-09-14.

**Resolution:** Counterfactual computed Monday 2026-09-28, date-pinned Mon 2026-09-21 close -> Fri 2026-09-25 close (yfinance daily bars, unadjusted closes): ALL $242.86 -> $227.60 = **-6.28%**, XOM $158.30 -> $160.59 = +1.45%, AMD $615.52 -> $630.63 = +2.45%, HIG $130.73 -> $124.23 = -4.97%, DE $684.73 -> $690.46 = **+0.84%**. Shadow book (ALL 24.3 / XOM 19.7 / AMD 16.8 / HIG 15.7 / DE 14.0) = **-1.49%**; official book on the same Monday-close basis (XOM 19.7 / AMD 16.8 / HIG 15.7) = **-0.08%**; delta **-1.41pp -- THE BLOCK PROTECTED THE BOOK** (for reference the Tracker, on Monday-open entries, booked +0.41% vs SPY +0.67%). **Answer to the question this entry was written to answer:** the fired invalidation split 1-1 for the second straight week, but the split is not symmetric. ALL, whose XLF line fired, lost another -6.28% as XLF broke to $54.84 (-1.90%); DE, whose XLI line fired, drifted +0.84% with XLI back-and-filling under its 200D. Two weeks of evidence: the names whose line fired averaged -3.91% (ALL) and +1.03% (DE) over 9/14-9/25 -- this week the block cost 0.84% on the DE sleeve and saved 6.28% on the ALL sleeve. A fired thesis-invalidation IS a reason not to re-enter; the lines are not too tight.

---

### Week of 2026-09-14 -- TRIGGER BLOCK: EVRG + AES Dropped at Booking (DOW Rule), Utilities Sleeve Blocked Entire

**Trigger:** The pre-publication booking trigger check (the DOW rule) fired on the engine's #2 consensus pick (EVRG, Ophelia, 17.8%) and #5 (AES, Cecil, 6.9%), plus both of Ophelia's promotion backups (NI, AEP). All four are utilities and all four fail the same falsifiable, repo-stated gate: `wiki/utilities.md` line 112 declares the sector's own bias verbatim -- **"Bias: bearish below $43.00, full-stop."** XLU closed **$42.39** (macro/facts.json sector_etf.XLU, 2026-09-11), 61 cents inside that zone, with the 50D ($44.22) crossed below the 200D (mini death-cross, utilities.md line 103), the 10Y at 4.975% (2.5bp from the 5.00% crisis line) and an ~87-90%-priced hike landing Wednesday Sep 16. AES was **already trigger-blocked once** under this rule on 2026-08-31 at a 10Y of 4.72%; the 10Y is now 25bp higher, so the blocking condition has worsened, not healed.

**Booked (official, Tracker-measured):** ALL 18.3% / PSX 16.7% / HIG 14.8% / DE 10.0% / cash 40.2%.

**Shadow (what the unconstrained engine book would have been):** ALL 18.3% / EVRG 17.8% / PSX 16.7% / HIG 14.8% / AES 6.9% / cash 25.5% -- the pipeline's post-risk-control consensus book with no booking trigger check applied.

**Overlap:** ALL, PSX, HIG.

**Divergence detail:** The blocked weight (EVRG 17.8% + AES 6.9% = 24.7%) was **not** renormalized into the surviving picks. One promotion was made -- DE at the 10.0% minimum position floor, Marky's #3 and the next candidate that passes its own trigger -- and the remaining 14.7% was left as cash. Concentrating a book because two names were blocked would invert the purpose of the block. A deliberate second choice is recorded here: XLU's next level down is $42.23 and XLU closed $42.39, so a trigger written against $42.23 rather than the wiki's stated $43.00 would have let both utility picks through. That was refused as trigger-shopping.

**Resolution:** Counterfactual computed 2026-09-21 (block below), date-pinned Mon 2026-09-14 close -> Fri 2026-09-18 close: the EVRG/AES shadow book (25.5% cash variant) against the official booked week. The specific question this entry exists to answer: **did blocking the utilities sleeve the day before an ~88%-priced hike protect the book, or did it cost the book the relief trade that wiki/utilities.md itself calls "the fastest money on the board" if the hike reads as finishing something?** Both directions are live and the entry is written before the answer is known.

**Counterfactual (computed 2026-09-21, date-pinned Mon 2026-09-14 close -> Fri 2026-09-18 close, yfinance adjusted daily bars):**

| Ticker | Shadow Wt | Official Wt | Mon 9/14 Close | Fri 9/18 Close | Return |
|---|---|---|---|---|---|
| ALL | 18.3% | 18.3% | $258.48 | $249.83 | -3.35% |
| EVRG | 17.8% | -- (blocked) | $80.86 | $79.78 | -1.34% |
| PSX | 16.7% | 16.7% | $257.06 | $273.13 | +6.25% |
| HIG | 14.8% | 14.8% | $137.59 | $131.89 | -4.14% |
| AES | 6.9% | -- (blocked) | $14.80 | $14.83 | +0.20% |
| DE | -- | 10.0% (promoted) | $681.46 | $683.99 | +0.37% |
| **Shadow book (25.5% cash)** | | | | | **-0.41%** |
| **Official book, same Mon-close basis (40.2% cash)** | | | | | **-0.14%** |
| **Delta (shadow - official)** | | | | | **-0.26%** |
| Official book as TRACKED (Fri 9/11 close entry basis, see exit-shadow.md) | | | | | +0.23% |
| SPY (Mon-close basis) | | | | | +0.36% |

**Answer to the question this entry was written to settle: the block protected the book, modestly.** The hike landed (+25bp, 12-0, 3.75-4.00%) and the 10Y printed its first close above 5.00% the same day; it did NOT read as "finishing something" -- XLU went on to a 52-week closing low ($41.10, -3.04% W/W, wiki/utilities.md 2026-09-19). The blocked sleeve (EVRG -1.34%, AES +0.20% -- AES is pinned near $14.80 and barely moves) would have contributed -0.22pp; DE, the promotion, contributed +0.04pp. The relief-trade scenario did not arrive. Second trigger-block on record where the block was right (AES 2026-08-31 was the first). Note: both books lost to SPY on this basis -- the P&C pair (ALL -3.35%, HIG -4.14%) did the damage in BOTH, so this counterfactual isolates the utilities decision only.

---

### Week of 2026-08-31 -- TRIGGER BLOCK: AES Dropped at Booking (DOW Rule)

**Trigger:** The pre-publication booking trigger check (2026-08-10 doctrine -- the DOW rule) fired on Cecil's engine #3. AES's thesis as documentable from repo evidence is the defensive-yield / bond-proxy framing, and the Council's own condition for that trade -- Ophelia's "won't touch bond proxies until the 10-year backs off 4.60%" (wiki/synthesis.md, Consensus Synthesis) -- is VIOLATED as of booking: 10Y 4.72% (macro/facts.json, 2026-08-29). Reinforced by the synthesis "zero utilities" posture, the XLU "Short/avoid; trend broken" watchlist line, and XLU's technicals (below the $43.00 broken floor; 50D $44.69 / 200D $44.71 unreclaimed -- wiki/utilities.md Technical Levels). VICI's -3.00% close this same morning (booked 1bp from its own 10Y invalidation) is the second thin-margin rate-sensitive loss in three weeks.

**Booked (official, Tracker-measured):** ALL 13.3% / HIG 13.3% / cash 73.4%.

**Shadow (what the unconstrained engine book would have been):** ALL 13.3% / HIG 13.3% / AES 13.3% / cash 60.1% -- the pipeline's post-risk-control book with no booking trigger check.

**Overlap:** ALL, HIG.

**Counterfactual P&L (computed 2026-09-08, date-pinned Mon 2026-08-31 close -> Fri 2026-09-04 close):**

| Ticker | Mon Close | Fri Close | Return | Weight | Weighted |
|---|---|---|---|---|---|
| ALL | $260.64 | $259.57 | -0.21% | 13.3% | -0.03% |
| HIG | $138.14 | $138.37 | +0.17%* | 13.3% | -0.01%* |
| AES | $14.74 | $14.79 | +0.34% | 13.3% | +0.05% |
| **Shadow Total** | | | **+0.01%** | | |
| **Official Total** | | | **-0.04%** | | |
| **Delta** | | | **+0.05%** | | |

*Note: HIG's shadow-book row keeps the Tracker's own booked leg (weight/weighted return -0.01%, matching the official book's HIG contribution) rather than a distinct HIG close-to-close read, since HIG is an overlap ticker priced identically in both books -- the divergence is isolated to the AES-for-cash swap. AES's close-to-close return (+0.34%, Monday $14.74 -> Friday $14.79) very nearly offset ALL and HIG's combined drag, so the shadow book would have edged out the official book by +5bps this week -- a rounding error, not a lesson. The DOW rule's trigger block (10Y > 4.60%) held for its own stated reason; it simply didn't cost anything this particular week.

**Resolution:** Block honored; the 13.3% rides as cash per doctrine ("promote the next consensus candidate and run the same check on it, or leave the weight as cash" -- CRM, the next candidate, failed the 10% min-position floor at raw ~6.5% and was not promoted). Cecil's concession is logged in the report's Council Deliberation #1 and his journal. If the 10Y backs off 4.60% or XLU reclaims $43.00, AES at a real 5.5x trailing P/E is a legitimate revisit candidate.

**Links:** [Report](reports/2026-08-31-report.md)

---

### Week of 2026-08-10 -- ENGINE ABORT: Sanity Gate Blocked the Book (4-Way Tie at 108.00)

**Trigger:** The pre-publication sanity gate (hard block, 2026-07-30 doctrine) fired during the 9:03 AM scan: Ophelia's engine produced **4 tickers tied at exactly 108.00** (MSFT, NOW, ORCL, AVGO -- identical base scores plus identical +6 wiki nudges), exceeding the 3-tie limit. Root causes, found same-session: (1) **SPY alias bug** -- `resolve_ticker_alias` maps SPY -> 'S&P 500' but the live price cache keys 'SPY', so every SPY history lookup silently returned []; Ophelia's market-regime term was flat-15 for all names, her volatility discount was zeroed, and her regime theses mislabeled a +3.2% SPY week 'bearish'. (2) **Clamp saturation** -- with Technology up +7.3% on the week, rotation 40 + flow 12 + regime 30 + momentum 12 + rel 8 all pinned at their ceilings for every strong Tech name, making exact ties arithmetically certain.

**Engine repairs shipped same-session (local scan_pipeline):** (1) `get_price_history` now falls back to the raw ticker when the alias resolves to an uncached key; (2) Ophelia Fix 5 de-saturation -- vol band widened 1x -> 4x SPY vol, weekly-momentum clamp +5% -> +12%, relative-momentum clamp +5pp -> +15pp. The repaired engine differentiates cleanly (Ophelia: VSAT 86.9 / ZS 79.0 / HPE 75.6; Marky: AXON 88.4 / VRTX 83.9 / VSAT 81.7; Cecil: PPG 77.0 / ACN 76.1 / SMCI 70.7) and passes the gate.

**Booked (official, Tracker-measured):** NOTHING. The hard rule is explicit -- a failed gate means no book, and a mid-session repair does not un-fire the gate. Cash is a position. This is the first abort in the Council's history.

**Shadow (what the repaired engine would have booked):**

| Ticker | Weight | Sponsor | Rationale |
|---|---|---|---|
| VSAT | 26.0% | Ophelia | Technology rotation anchor; macro score 111; also Marky's #3 (breakout, score 99) |
| AXON | 25.0% | Marky | Strongest tape: +16.0% 4W return, breakout above 4-week MA |
| PPG | 20.0% | Cecil | Deep value at a REAL 16.9x (pe_source: real); score 87 |
| VRTX | 15.8% | Marky | Low-vol uptrend, 2.3% weekly vol, score 99 |
| ACN | 13.2% | Cecil | Quality at a real 14.0x; booked last week at 27.4% and returned +3.46% |

**Overlap:** n/a (no official book).

**Notes:** The shadow book would have run 100% allocated into a week with 3+ regime flags raised (NFP -23K broken threshold, DXY <100 second week, VIX 14.90 complacency) and the July CPI binary on Tuesday 8/12 -- the 10% cash floor (2026-08-09 doctrine) would have forced a trim of ACN or VRTX to ~90% had this book been eligible. Also note the abort killed a genuinely differentiated Cecil/Marky signal to punish an Ophelia engine defect; the repair, not the abort, is the fix. Second Ophelia tie in three weeks (11-way 2026-07-27, 4-way today) -- her harness revision is now on the table per scoreboard escalation rule 5.

**Counterfactual P&L (computed 2026-08-17, date-pinned Mon 2026-08-10 close -> Fri 2026-08-14 close):**

| Ticker | Mon Close | Fri Close | Return | Weight | Weighted |
|---|---|---|---|---|---|
| VSAT | $84.83 | $82.87 | -2.31% | 26.0% | -0.60% |
| AXON | $596.33 | $612.83 | +2.77% | 25.0% | +0.69% |
| PPG | $115.48 | $114.11 | -1.19% | 20.0% | -0.24% |
| VRTX | $523.91 | $505.75 | -3.47% | 15.8% | -0.55% |
| ACN | $178.25 | $176.89 | -0.76% | 13.2% | -0.10% |
| **Shadow Total** | | | **-0.79%** | | |
| **Official Total** | | | **+0.00% (cash)** | | |
| **Delta** | | | **-0.79%** | | |

The abort SAVED the book 79 bps: the repaired engine's would-be picks lost -0.79% on the week while the official book sat in cash (SPY +0.43% over the same Mon-close -> Fri-close window; shadow alpha vs SPY -1.22%). VRTX (-3.47%) and VSAT (-2.31%) did the damage; only AXON (+2.77%) worked. The gate's first abort is net-positive in hindsight -- process discipline 1, engine 0.

**Resolution:** Abort honored. Repairs shipped local-only (scan_pipeline is not in the repo). Next Monday's gate is the test of Fix 5. Logged 2026-08-10; counterfactual computed 2026-08-17.

**Links:** [Report](reports/2026-08-10-report.md)

---

### Week of 2026-08-03 -- Data-Integrity Incident: Fabricated P/E on a Booked Pick

**Trigger:** Post-session review found Cecil's #2 position SYM (23.6% weight) carried the thesis "Deep value at 11.3x earnings." SYM (Symbotic) is GAAP loss-making -- trailing P/E deeply negative (~-423), forward P/E ~85. The 11.3x was a hash-based deterministic fallback, not data: the weekly yfinance refresh sources no trailing P/E for negative-EPS names, and `get_pe()` silently substituted a fabricated multiple (the 7/20 audit's "hash numerology," resurfacing through the fallback path).

**Also affected (retro):** DOW's 2026-07-27 thesis quoted "P/E: 13.7" -- same fallback (DOW was in the 24-ticker unavailable list). It won +4.30% anyway; the thesis was still fabricated. 24 of 277 universe tickers had no real P/E on the 2026-08-03 refresh (SYM, DOW, COIN, MRNA, BK, INTC, ZS, and 17 others).

**Engine repair (local, 2026-08-03):** (1) refresh failures are now recorded (`PE_UNAVAILABLE`) and `get_pe()` returns None for them -- fabrication banned; (2) negative trailing P/Es are kept as real data and score ZERO value (a negative multiple is not deep value); (3) theses print no multiple unless the P/E is real and positive; (4) every pick carries `pe_source` (real/none/synthetic) and the pre-publication sanity gate BLOCKS any booked pick with synthetic provenance or a quoted multiple on negative EPS.

**Booked exposure at risk:** SYM 23.6% of the Council book, booked on a fabricated value anchor, and Symbotic reported earnings Wednesday 2026-08-05. The official book is never rewritten -- the position stands -- but the entry is recorded here as a model-risk flag.

**Outcome (logged 2026-08-08):** the risk fired. SYM closed 46.52 on earnings day (8/05), then gapped down to close 39.60 on 8/06 (-14.9% overnight) and finished the week at 40.18. From the Monday 43.21 entry: **-7.0% on the week for a quarter-of-the-book position** -- the single worst pick of the week, sized on a fabricated multiple. The paper trail warned about exactly this three days before the print. Counterfactual (engine-repaired) book: SYM's value leg scores 15 neutral instead of ~30 deep-value, and no "deep value" thesis exists to justify the weight; whether SYM still makes top-3 on quality/safety alone is a live question for next Monday's scan.

**Resolution:** Engine fixed same-day (see above). Counterfactual P&L not computable -- the repair changes thesis text and score composition, not just prices. SYM earnings outcome logged above (2026-08-08).

**Links:** [Report](reports/2026-08-03-report.md)

---

### Week of 2026-07-27 -- Engine Sanity Failures

**Trigger:** Pipeline sanity checks fired two warnings during the scan: (1) Marky's confidence scores were **flat** -- all three picks (MMM, VTR, INTU) received identical confidence of 95, indicating the confidence model failed to differentiate conviction; (2) Ophelia's macro engine produced **11 tickers tied at the top score** (NRG, DUK, EIX, and 8 others all scored 91), meaning the sector-rotation signal degenerated and the consensus tie-breaker arbitrarily selected NRG. These are engine bugs, not data outages.

**Booked (official, Tracker-measured):**

| Ticker | Weight | Sponsor |
|---|---|---|
| HON | 23.3% | Cecil |
| MMM | 23.3% | Marky |
| NRG | 22.3% | Ophelia |
| DOW | 15.5% | Cecil |
| VTR | 15.5% | Marky |

**Shadow (what a corrected engine should have produced):**

| Ticker | Weight | Sponsor | Rationale |
|---|---|---|---|
| HON | 23.3% | Cecil | Repo-validated: synthesis.md watchlist, beat + raised guidance, 9.3x ex-Aero -- keep |
| MMM | 23.3% | Marky | Repo-validated: synthesis.md watchlist, turnaround real, momentum confirmed -- keep |
| CEG | 22.3% | Ophelia | Replace NRG -- synthesis.md names CEG/VST as data-center power demand, not generic utilities |
| SPG | 15.5% | Cecil | Replace DOW -- Scar Rule 1 violation (DXY>101 + 10Y>4.5% = no commodity longs); SPG is synthesis.md's cheapest XLRE name with positive carry narrative |
| JNJ | 15.5% | Marky | Replace VTR -- synthesis.md shows JNJ +4.1% follow-through, strongest pharma chart; VTR has no wiki support and duration risk at 4.70% 10Y |

**Overlap:** HON, MMM only.

**Notes:** The Dissonance Review (report Section 6) documented all five disagreements. Cecil conceded on DOW (Scar Rule 1 violation). Marky conceded on VTR (duration risk, no wiki support). Ophelia conceded on NRG (generic placeholder, engine tie-resolution arbitrary). The flat-confidence and tie-scoring bugs mean the official book overstates conviction on two picks and underweights the best alternatives.

**Counterfactual P&L (computed 2026-08-03):**

| Ticker | Mon Close | Fri Close | Return | Weight | Weighted |
|---|---|---|---|---|---|
| HON | $245.75 | $243.05 | -1.10% | 23.3% | -0.26% |
| MMM | $178.23 | $176.28 | -1.09% | 23.3% | -0.25% |
| CEG | $270.00 | $262.75 | -2.69% | 22.3% | -0.60% |
| SPG | $231.67 | $229.37 | -0.99% | 15.5% | -0.15% |
| JNJ | $265.95 | $256.35 | -3.61% | 15.5% | -0.56% |
| **Shadow Total** | | | **-1.82%** | | |
| **Official Total** | | | **-1.52%** | | |
| **Delta** | | | **-0.30%** | | |

The shadow book underperformed the official book by 30 bps. The tie-breaker arbitrary pick (NRG at -2.74%) was actually less damaging than the corrected alternative (CEG at -2.69%), but the DOW replacement (SPG at -0.99% vs DOW at +4.30%) and JNJ replacement (JNJ at -3.61% vs VTR at -7.04%) both moved in the shadow's favor. Net: the engine bugs cost 30 bps this week -- within noise, but the process failure is the real loss.

**Resolution:** Booked week left intact -- the Tracker measures what the Council actually booked. The engine bugs are logged for repair before the 2026-08-03 scan: (1) Marky confidence model must differentiate by volume confirmation and earnings-catalyst presence; (2) Ophelia tie-breaker must weight wiki watchlist presence and synthesis.md favorability. Counterfactual P&L computed 2026-08-03.

**Links:** [Report](reports/2026-07-27-report.md) . [Council Scorecard](scorecards/2026-07-27-council-scorecard.md)

**Data repair (2026-07-30):** Trigger: data pollution -- the fed_stance field carried a scraped Fed press-release headline ("Agencies issue joint statement...") in four locations. Fields repaired: fed_stance x4 (reports/2026-07-20-report.md, reports/2026-07-27-report.md, portfolio/history/2026-07-20.yaml, portfolio/current.yaml); current.yaml carries the post-FOMC read (Hold at 3.50-3.75%, 9-3 vote, three dissents for a hike). No book change -- picks, weights, prices, and P&L untouched. Defense in depth: tracker.py now validates that the stance line leads with a recognized stance word; a scraped headline lands as null with a WARN instead of poisoning the book.

---

### Week of 2026-07-20 -- Engine Audit Fixes

**Trigger:** Full pipeline audit after every pick clustered alphabetically (the "A" bias). Root causes: snake/camel key mismatch in 3 files, sector rotation that could never fire (Friday-labeled bars vs Monday exact-match), hash-based fake P/Es, bucketed scores with alphabetical tie-breaks, leaky consensus cap, free volatility points on missing data. Six fixes shipped 2026-07-21.

**Booked (official, Tracker-measured):**

| Ticker | Weight | Sponsor |
|---|---|---|
| ACN | 30.2% | Marky |
| AMAT | 23.3% | Cecil |
| ADBE | 20.7% | Marky |
| AMGN | 15.5% | Cecil |
| ADSK | 10.3% | Marky |

**Shadow (fixed engine, same 2026-07-20 data):**

| Ticker | Weight | Sponsor |
|---|---|---|
| MPC | 30.0% | Ophelia |
| TRV | 21.6% | Cecil |
| ADBE | 21.6% | Marky |
| PYPL | 14.3% | Cecil |
| EOG | 12.5% | Ophelia |

**Overlap:** ADBE only.

**Notes:** Real trailing P/Es replaced hash numerology (AMAT was quoted at a fake 10.1x -- real ~= 53.5x). Ophelia's sector rotation fired for the first time ever (Energy leadership). Dynamic confidences replaced flat scores (75/100/15 -> 97.3/85.0/etc.).

**Counterfactual P&L (computed 2026-08-03, overdue since 2026-07-27 cron failure):**

| Ticker | Mon Close | Fri Close | Return | Weight | Weighted |
|---|---|---|---|---|---|
| MPC | $315.31 | $309.24 | -1.93% | 30.0% | -0.58% |
| TRV | $368.50 | $387.26 | +5.09% | 21.6% | +1.10% |
| ADBE | $234.74 | $225.11 | -4.10% | 21.6% | -0.89% |
| PYPL | $56.82 | $56.15 | -1.18% | 14.3% | -0.17% |
| EOG | $141.09 | $146.39 | +3.76% | 12.5% | +0.47% |
| **Shadow Total** | | | **-0.06%** | | |
| **Official Total** | | | **-1.83%** | | |
| **Delta** | | | **+1.77%** | | |

The shadow book outperformed the official book by **177 bps**. The fixed engine would have avoided the "A bias" trap (ACN -1.43%, AMAT +2.22%, ADBE -7.85%, AMGN +0.84%, ADSK -4.12%) and instead captured energy rotation (EOG +3.76%) and insurance strength (TRV +5.09%). The ADBE pick was the only overlap, and it was the worst performer in both books (-7.85% official, -4.10% shadow -- different due to Monday open vs Monday close basis). The lesson: alphabetically-biased engine selection cost real money.

**Resolution:** Booked week left intact -- the Tracker measures what the Council actually booked. Engine fixes shipped 2026-07-21. Counterfactual P&L computed 2026-08-03 (overdue since 2026-07-27 cron failure missed the scheduled close).

**Links:** [Report](reports/2026-07-20-report.md) . [Council Scorecard](scorecards/2026-07-20-council-scorecard.md)

---

*Newest entries on top. Always link the week's report and scorecard. When in doubt: log it -- a shadow entry costs nothing, a lost lesson costs returns.*