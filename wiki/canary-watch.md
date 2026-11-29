# Wiki — Canary Watch

> **The Early Warning System for the Market Consciousness Orchestra**
>
> *"The canary does not predict the mine collapse. It simply dies first. Watch the canary."* — Marky

> **Truth layer:** every macro number on this page equals `macro/facts.json` (generated 2026-11-28, same fetch, commit 7a21a32, pushed 19:57 ET ahead of Synthesis). Week ending Friday 2026-11-27 closes: **four sessions** (Thanksgiving Thursday closed, Friday a half session). `truth_check --facts` before push: **28 ok / 0 warn / 0 fail / 0 skip**. Bitcoin's Fri 11/27 UTC bar ($59,866) is the value of record.

> **Run note: on time.** Saturday run from 19:47 ET. **WTI and gold are from the 2026-11-27 feed** (`data/market_state.json`), not stale. **FRED timed out from the runner's own connection again** (ninth week, Python and curl both); all nine series were fetched through a second network path and the values used are the ones that path returned. FRED's Treasury series are posted through **Wed 11/25**; the ICE credit series carry a **Thu 11/26** row that equals Wednesday's level (US holiday); T10YIE is posted through Fri 11/27. **Friday is not in the credit or 2-year rows.** **No row on this page is stale.** Finviz Elite breadth ran cleanly and matches the constituent compute within one name. Holiday-week caveat: Friday's half session had thin volume, so its breadth, put/call and VIX prints carry less weight than a full day.

---

## VOLATILITY REGIME

| Metric | Current | 1W Ago | 1M Ago | Regime |
|---|---|---|---|---|
| VIX | **23.81** | 35.89 | 17.20 | 🟡 **Every session over 20, none over 30: 26.62 / 26.36 / 28.29 / 23.81; Friday the low of the week** |
| VIX 20-Day MA | ~23.82 | ~21.70 | — | — |
| VIX Trend | **-33.7% WoW** | — | — | — |
| VIX3M (term structure) | 23.82 (VIX/VIX3M **1.000**) | 30.94 (1.160) | 19.37 (0.888) | 🟡 **Backwardation all week, flat by Friday: 1.044 / 1.035 / 1.076 / 1.000** |
| Implied SPY Move (30D) | ~±6.9% | ~±10.4% | — | — |
| VVIX (VIX of VIX) | **107.84** | 138.03 | 98.01 | 🟡 **117.36 / 114.07 / 115.38 / 107.84** |
| Total Put/Call Ratio (CBOE) | 0.83 (4-session avg 0.93) | 1.13 (5D avg 1.02) | 0.85 | 🟢 **0.94 / 0.95 / 0.98 / 0.83; no close over 1.00** |
| Equity Put/Call Ratio (CBOE) | 0.58 (4-session avg 0.59) | 0.77 (5D avg 0.71) | 0.58 | 🟢 **0.55 / 0.57 / 0.64 / 0.58** |

> *Source note: VIX prints vary by vendor — discrepancies of ~2–3 pts are common across quote sources (delayed feeds, spot vs. VX futures, stale prints). Canonical reference: CBOE official close / FRED VIXCLS. This week the Friday close was cross-checked against the **CBOE official daily history file (VIX_History.csv): Fri 2026-11-27 close 23.81, high 27.52, low 23.81** (the close was the low), an exact match for Yahoo ^VIX on every session. **FRED VIXCLS** is posted through Thu 11/26 and agrees on Mon–Wed. All three sources carry a **Thu 11/26 print of 26.80** on a day the US stock market was closed; it is left out of every count on this page. Monday's CBOE low of 15.39 is a bad tick in the file, not a level the index traded at. **Put/call ratios** are from CBOE's official daily market statistics file (cdn.cboe.com daily_options), Fri 2026-11-27 vs. Fri 2026-11-20 and Thu 2026-10-29 (20 sessions back); this week's average is four sessions (no Thursday file), last week's five. Index put/call 1.08 Friday (4-session avg 1.11, from 1.12). SPX + SPXW + SPXO 1.09 Friday (avg 1.13, from 1.26).*

**Marky Interpretation:** Last week I said I would wait for the ratio to go back under one and for a day with more advancers than decliners. I got four days of the second and, on Friday, a ratio of exactly **1.000** (23.81 against 23.82). VIX lost a third, from 35.89 to **23.81**, and VVIX fell 30 points to 108. It is not a green reading: VIX stayed over 20 on every session, the term structure was inverted Monday to Wednesday, and Friday's low close came on a half day with thin volume. The options market is calmer than the index: total put/call never closed over 1.00 and equity put/call at 0.58 is where it was a month ago, before any of this started.

---

## YIELD CURVE

| Maturity | Yield | 1W Change | 1M Change | Implication |
|---|---|---|---|---|
| 13-Week (T-Bill) | 4.153% | +0.031% | +0.155% (vs. 3.998% on 10/29) | **Closes 4.147 / 4.168 / 4.155 / 4.153; December hike ~95% (CME FedWatch Nov 18), later reports near 99% (wiki/economic-calendar.md)** |
| 2-Year | **4.61%** (FRED DGS2, Wed 11/25 — see note) | **-0.19%** (vs. 4.80% Wed 11/18) | -0.06% (vs. 4.67% Wed 10/28) | **4.63 / 4.63 / 4.63 / 4.61 Fri–Wed; Friday 11/27 not yet posted** |
| 5-Year | 4.746% | +0.045% | -0.055% | Closes 4.728 / 4.712 / 4.660 / 4.746 |
| **10-Year** | **4.936%** | **+0.024%** | -0.053% (vs. 4.989%) | 🟢 **Second Friday under 5.00%: closes 4.918 / 4.904 / 4.848 / 4.936; +8.8 bps on the half day** |
| **10Y–2Y Spread** | **~+33 bps** (Fri 10Y vs. Wed 2Y — see note) | +18 bps vs. last week's +15 | — | **Mixed-day number; same-day Wednesday basis +24** |
| **10Y–5Y Spread** | **~+19.0 bps** | -2.1 bps (was +21.1) | — | Slightly flatter |
| **10Y–3M Spread** | **~+78 bps** | -1 bp (was +79) | — | **Unchanged in substance** |

> *2Y source: FRED DGS2, Wed 2026-11-25 (latest posted print; the 2-year did not trade Thursday and Friday is not yet posted), so the 10Y–2Y spread in facts.json pairs Friday's 10Y with Wednesday's 2Y. Same-day Wednesday (FRED DGS10 4.85% vs. DGS2 4.61%) the spread is +24, against +28 on Thu 11/19. Last week's mixed-day +15 is now replaceable: Fri 11/20 posted at DGS2 4.63% / DGS10 4.92%, +29 same-day. ^IRX is a discount-basis T-bill yield; FRED's constant-maturity 3M (DGS3MO) was 4.34% Wednesday, about 18 bps higher. This page and facts.json use ^IRX for series continuity.*

**Ophelia Interpretation:** The rates market spent the week where Friday 11/20 left it. The 10-year moved only **+2.4 bps to 4.936%**, a second Friday under 5.00%, with stocks up 5.6%: the bond rally was not given back when the fear went away. The front end kept falling: the 2-year is **4.61%**, 19 bps under the week before, even though core PCE rose 0.3% and the year-on-year rate went to 3.3% (wiki/economic-calendar.md) and a December hike is still priced. The 10Y breakeven ended where it started, **2.15%** (T10YIE, Fri 11/27), so the real 10-year is about **2.79%**, from ~2.76%. No maturity is inverted. The 10-year is 31.4 bps under the 5.25% crisis line and 18.6 bps over 4.75%.

**Yield Curve Regime:** 🟡 **Positive and steady; the 2-year is drifting lower against a priced hike.** 10Y 4.936%, 6.4 bps under 5.00%. Next gates: **ISM Manufacturing and JOLTS Dec 1; ISM Services and claims Dec 3; November payrolls Dec 4 (consensus 90K); FOMC Dec 8–9; November CPI Dec 10.**

---

## CREDIT SPREADS

> *OAS rows are FRED's **Thu 2026-11-26** prints (US holiday; each equals or is one basis point off Wednesday's), with Thu 11/19 as the week-ago column and Thu 10/29 as the month-ago column. **Friday Nov 27 is not in these rows.** Last week's open question is answered: Friday Nov 20 posted at **HY 376, IG 98, HY–IG 278**, the widest print of the fetch. HYG and LQD are live Friday closes.*

| Spread | Current | 1W Ago | 1M Ago | Regime |
|---|---|---|---|---|
| HY OAS (ICE BofA US HY, BAMLH0A0HYM2) | **377 bps** (Thu 11/26) | 352 bps | 326 bps | 🟡 **376 / 363 / 372 / 377 / 377 since Fri 11/20; widest since this fetch began (Oct 5)** |
| IG OAS (ICE BofA US Corp, BAMLC0A0CM) | 99 bps (Thu 11/26) | 94 bps | 89 bps | 🟡 **98 / 97 / 98 / 99 / 99** |
| **HY–IG Spread** | **278 bps** (Thu 11/26) | 258 bps | 237 bps | 🟡 **OVER 250 for eight prints running (from 11/17): 278 / 266 / 274 / 278 / 278 this week** |
| EM Corporate OAS (BAMLEMCBPIOAS) | 202 bps (Thu 11/26) | 184 bps | 173 bps | 🟡 **198 / 196 / 197 / 203 / 202; over 200 from Wednesday** |
| CCC & Lower OAS (ICE BofA, BAMLH0A3HYC) | **1,417 bps** (Thu 11/26) | 1,361 bps | 1,325 bps | 🔴 **1,402 / 1,387 / 1,405 / 1,417 / 1,417; widest since this fetch began** |
| **HYG Price** | **$76.61** | **$76.33** | $77.43 (10/30) | 🟡 **+0.37%; a fifth of SPY's week** |
| **LQD Price** | **$104.00** | **$103.69** | $104.27 (10/30) | 🟢 **+0.30%** |

**Cecil Interpretation:** This is the divergence I said to watch for. **SPY rose 5.58% and high yield widened 25 bps**, to **377**. HY–IG has now printed over 250 eight times in a row and sits at **278**; the Friday 11/20 print that was missing last week came in at 278, and Wednesday matched it after a stock rally of more than 5%. **CCC went to 1,417**, again the widest of the fetch, and CCC-minus-HY is about **1,040 bps**, from 1,009. EM corporates crossed 200. HYG rose only 0.37%. Equities bounced on the Huang news and the bills did not move; credit did not take part. It is still orderly: HY–IG is 72 bps under the 350 red line and IG at 99 bps is not stressed.

**Credit Regime:** 🟡 **Over the line and wider, with stocks up.** HY–IG 278 on Nov 26, the eighth straight print over 250; HY OAS 377; CCC 1,417. Friday's half-day print posts Monday.

---

## MARKET BREADTH

> *S&P 500 rows are computed from the daily closes of the 502 constituents with a Fri 2026-11-27 print (Yahoo, list from Wikipedia's S&P 500 table, 503 members; 50D/200D = simple MA of closes; a new high/low means the day's high/low reached the trailing 252-session extreme). They are cross-checked against **Finviz Elite** (`finviz_elite breadth`, S&P 500 universe, 503 members), which agrees exactly on decliners (94), members above the 50-day (318) and the 200-day (297), new highs (11) and new lows (0), and within one name on advancers (408 vs. 407 here), giving 63.22% vs. 63.5% here on % above 50D and 59.05% vs. 59.5% on % above 200D; the gaps are denominators (501 / 499 members with full history here, 503 there). Market-wide rows are Finviz's NYSE + Nasdaq + AMEX stock totals for Friday (5,554 stocks, ETFs and funds excluded). The 5D average includes Fri 11/20; the 1M comparison is Thu 10/29, 20 sessions back, recomputed on the current member list.*

| Metric | Current | 5D Avg | 20D Avg | Regime |
|---|---|---|---|---|
| S&P 500 Advance/Decline (Fri) | **4.33** (407 up / 94 down) | 2.97 | 1.71 | 🟢 **Advancers 418 / 346 / 371 / 407; every session of the week more up than down** |
| Market-wide Advance/Decline (Fri, Finviz) | 3.52 (4,161 up / 1,181 down) | — | — | 🟢 **From 0.19 a week ago** |
| S&P 500 New 52-Week Highs | **11** | 8.6 | 18.4 | 🟡 **2 / 10 / 19 / 11** |
| S&P 500 New 52-Week Lows | **0** | 9.4 | 6.0 | 🟢 **6 / 4 / 12 / 0; highs beat lows on three of four days** |
| Market-wide New Highs / Lows (Fri, Finviz) | 120 / 101 | — | — | 🟡 **From 38 / 1,137; roughly even** |
| **S&P 500 % Above 50D MA** | **63.5%** (1W 42.7%, 1M 64.9%) | 54.6% | 62.0% | 🟢 **Back over 50% from Monday: 52.3 / 55.1 / 59.3 / 63.5; +20.8 pts in a week** |
| **S&P 500 % Above 200D MA** | **59.5%** (1W 45.7%, 1M 63.6%) | 53.2% | 58.2% | 🟢 **+13.8 pts on the week** |
| Market-wide % Above 50D / 200D (Fri, Finviz) | 37.6% / 36.2% | — | — | 🔴 **From 24.4% / 29.3%; still under 40%** |
| Equal-Weight (RSP) vs. Cap-Weight (SPY), 1W | **-0.31 pts** (RSP +5.27% vs. SPY +5.58%) | — | 1M: **+6.14 pts** | 🟢 **Broad rally, slightly cap-led** |
| Sector ETFs above own 50D MA | **7 of 12** (XLY, XLB, XLF, XLRE, XLV, XLU, XLP) | — | — | 🟡 **From 3; XLC 47 cents under ($107.48 vs. $107.95)** |

**Marky Interpretation:** Breadth undid most of last week in four sessions. **63.5% of S&P members are above the 50-day**, up 20.8 points and back to where it was a month ago; **59.5% are above the 200-day**. Every session had more advancers than decliners, and Monday had 418 up against 83 down. New lows went to zero on Friday. **SPY rose 5.58% to $728.32**, but it did not get back over its averages: it is **0.7% under its 200-day ($733.34)**, 3.8% under its 50-day ($757.20) and 6.5% under the October 6 closing high. Equal weight kept up (**RSP +5.27%**), so this was not five stocks. Finviz Elite agrees on every count within one name.

Outside the index the repair is partial. Market-wide, **37.6%** of stocks are above their 50-day, and new lows (101) still almost match new highs (120).

**Breadth Regime:** 🟢 **Cleared.** S&P 500 % above 50D (63.5%) is back over the 50% line. Market-wide gauges are still red.

---

## SECTOR CORRELATION MATRIX

*30-day rolling correlation of daily returns vs. SPY (30-calendar-day window, 21 sessions 2026-10-29 → 2026-11-27; the 1W-ago column is last week's published window ending 2026-11-20, which this fetch reproduces to three decimals for all twelve)*

| Sector | ETF | vs. SPY Correlation | 1W Ago | Regime |
|---|---|---|---|---|
| 🖥️ Technology | XLK | **0.946** | 0.921 | 🔥 **High beta** |
| 💻 Semiconductors | SMH | **0.902** | 0.871 | 🔥 **High beta** |
| ⚙️ Industrials | XLI | **0.888** | 0.856 | 🔥 **High beta** |
| 🛍️ Consumer Discretionary | XLY | **0.858** | 0.814 | 🔥 **High beta** |
| 📡 Communication Services | XLC | **0.817** | 0.667 | 🔥 **High beta (+0.150)** |
| ⛏️ Materials | XLB | **0.767** | 0.696 | 🟡 **Moderate, rising** |
| 🏦 Financials | XLF | **0.749** | 0.691 | 🟡 **Moderate, rising** |
| 🏠 Real Estate | XLRE | **0.600** | 0.559 | 🟡 **Moderate** |
| ⚡ Utilities | XLU | **0.591** | 0.345 | 🟡 **Moderate (+0.246)** |
| 🏥 Healthcare | XLV | **0.521** | 0.544 | 🟡 **Moderate, slightly lower** |
| 🍞 Consumer Staples | XLP | **0.168** | 0.117 | 🟡 **Low** |
| ⛽ Energy | XLE | **0.113** | 0.123 | 🟡 **Low** |

**Ophelia Interpretation:** **Ten of twelve correlations rose again**, this time on the way up. The window now holds both the selloff and the rebound, so it is measuring one market moving together in both directions. Utilities rose most for a second week, to **0.591** from 0.345, and communication services joined the high-beta group at **0.817**. Only healthcare (0.521) and energy (0.113) eased. Staples and energy are still the only low readings, and energy is the sector moving on its own news (Gulf supply, OPEC+ Sunday; #238).

**The key insight:** a 0.95 correlation for XLK means the index and technology are close to the same trade. The diversification inside equities is down to staples and energy, which is the same as last week.

**Alert:** No strict-criterion flip (positive → negative) this week. All twelve are positive.

---

## SECTOR ROTATION FLOW

*1-Day / 1-Week / 1-Month performance vs. SPY (1D = Fri 11/27 vs. Wed 11/25; 1W = Fri-to-Fri; 1M = 21 sessions from 2026-10-28). SPY: +1.62% / +5.58% / -5.70%.*

| Sector | ETF | 1D vs. SPY | 1W vs. SPY | 1M vs. SPY | Rotation Signal |
|---|---|---|---|---|---|
| 💻 Semiconductors | SMH | +2.54% | **+4.42%** | -16.78% | 🟢 **Rebound leader (+10.00%; Huang reinstated Nov 23), still 18% under its 50D** |
| ⛏️ Materials | XLB | +0.21% | +2.30% | +6.26% | 🟢 **+7.88%, best week on two-year bars; back over 50D and 200D (#237)** |
| 🖥️ Technology | XLK | +1.18% | +1.89% | -10.46% | 🟡 **+7.48% on the week, but 12% under its 50D** |
| 📡 Communication Services | XLC | +0.37% | +1.87% | +9.90% | 🟢 **+7.45% off the 52-week low (#239)** |
| 🛍️ Consumer Discretionary | XLY | +0.49% | +1.10% | +9.72% | 🟢 **+6.68%; back over the 200D (#235)** |
| ⚙️ Industrials | XLI | -0.02% | +0.29% | +3.96% | 🟡 **+5.88%; under both averages (#234)** |
| 🏦 Financials | XLF | -0.47% | -0.84% | +7.53% | 🟡 **+4.75%; over both averages** |
| 🏠 Real Estate | XLRE | -0.98% | -1.63% | +10.47% | 🟡 **+3.96%; over both averages** |
| 🏥 Healthcare | XLV | -1.34% | -1.66% | +8.19% | 🟡 **+3.93%** |
| 🍞 Consumer Staples | XLP | -1.21% | -3.13% | +12.42% | 🟡 **+2.45%; 52-week closing high (#236)** |
| ⚡ Utilities | XLU | -1.35% | -3.15% | +8.61% | 🟡 **+2.44%; under its 200D ($44.33)** |
| ⛽ Energy | XLE | -0.36% | **-3.67%** | -4.21% | 🟡 **+1.92%; under its 50D (#238)** |

**Ophelia Interpretation:** **All twelve sectors rose**, and the order flipped from last week: the sectors that fell most led the rebound (**SMH +10.00%, XLB +7.88%, XLK +7.48%, XLC +7.45%**) and last week's shelters lagged (**XLU +2.44%, XLP +2.45%, XLE +1.92%**). The desks tie the semiconductor move to NVIDIA reinstating its CEO on Nov 23 and the materials move to Beijing's market-support pledge on Friday (wiki/economic-calendar.md, #237). **The XLK leadership trigger is not crossed on the week** (+1.89 vs. SPY), but on a month XLK is **-10.46** behind SPY and SMH **-16.78**, past the red line on that horizon.

**The risk:** a rebound led by last week's losers, on four sessions and a half day, with technology and semiconductors still far under their 50-day averages, is a relief rally until it gets back over them.

---

## CROSS-ASSET SIGNALS

| Asset | Level | 1W Change | 1M Change | Implication |
|---|---|---|---|---|
| DXY (US Dollar Index) | **104.01** (Yahoo DX-Y.NYB) | +0.19% | +2.09% | 🟡 **52-week closing high 104.32 Monday; closes 104.32 / 103.81 / 103.67 / 104.01** |
| EUR/USD | 1.0972 | +0.02% | -1.88% | 🟡 **Fetch low 1.0908 Tuesday** |
| USD/JPY | 159.281 | -0.27% | +0.94% | 🟡 **Flat under 160** |
| GBP/USD | 1.3107 | +0.16% | -2.03% | 🟡 — |
| WTI Crude | **$83.08 (CLF27 settle, as_of 2026-11-27)** | **-0.4%** (feed, same contract) | **-20.2%** (feed, 4W) | 🟢 **Under $85; flat on the week despite Gulf strikes (#238)** |
| Gold | **$3,639.60 (GCZ26 settle, as_of 2026-11-27)** | **+3.6%** (feed) | **-6.3%** (feed, 4W) | 🟡 **A partial bounce after last week's -9.5%** |
| Copper | $5.5170/lb (HG=F front month) | +0.73% | -14.58% | 🟡 **Fell to 5.33 Wednesday, back up Friday** |
| Bitcoin | $59,866 (Fri 11/27 UTC close) | +1.82% | -22.45% | 🔴 **Still within $1,307 of the fetch's low close ($58,559, Jun 30)** |
| HY Bonds (HYG) | $76.61 | +0.37% | -1.06% | 🟡 **Lagged the stock rally** |
| IG Bonds (LQD) | $104.00 | +0.30% | -0.26% | 🟢 — |
| Long Treasuries (TLT) | $81.27 | -0.22% | -0.70% | 🟢 **Held last week's gain** |
| TIPS Breakeven (10Y) | 2.15% (FRED T10YIE, Fri 11/27) | 0.00 pts | -0.19 pts (vs. 2.34 on 10/30) | 🟡 **Near the fetch low (2.12, Nov 24–25); real 10Y ~2.79%** |

> *DXY from Yahoo's ICE DXY series (DX-Y.NYB), carried in macro/facts.json at 104.01 (tolerance 1%). 1W changes use this run's Yahoo fetch for both endpoints; 1M is vs. Fri 10/30. **FX daily bars:** per macro/README.md, Yahoo's daily bar for a pair closes near its open until the provider replaces it; facts.json carries the Fri 11/27 daily bars (159.281, 1.0972); Yahoo also shows a Sat 11/28 USD/JPY bar (159.515), not used. **WTI and gold (feed contract):** facts.json carries WTI $83.08 (CLF27, yahoo:CLF27.NYM) and gold $3,639.60 (GCZ26, yahoo:GCZ26.CMX), as_of 2026-11-27, from `data/market_state.json`; both passed `truth_check --facts` against the contracts' own bars. The continuous symbols CL=F and GC=F were not used. Weekly and 4-week changes are the feed's own (d1w / d4w); the WTI week is measured on the January contract, so last week's December-to-January roll is not read as a move. The feed job's Finviz cross-check shows @GC at $3,681.10, 1.1% over the feed's December settlement, probably a later contract; report only. **Bitcoin:** the Fri 11/27 UTC daily bar is present ($59,866, same value and as_of in facts.json).*

**Ophelia Interpretation:** **The liquidation stopped, but the havens did not reverse.** Treasuries kept last week's gain (TLT -0.22%, 10-year +2.4 bps) while stocks rose 5.6%, which is the bond market declining to follow equities back. **Gold recovered a third of its loss, +3.6% to $3,639.60.** **Bitcoin rose only 1.82%**, near its low, and **copper 0.73%**: the risk assets outside equities joined the bounce only a little. **WTI was flat at $83.08** even with Houthi strikes on Saudi refineries (#238); Brent's January contract rose 3.1% to $95.44 (press, via the energy desk), so the Gulf risk is in the Brent spread, not in WTI. **The dollar made a new 52-week closing high Monday (104.32)** and held 104.

**The risk:** the equity rebound has no confirmation from credit, Bitcoin or copper. If it is real, high yield should tighten next week.

---

## CANARY WATCH TRIGGER BOARD

| Signal | Status | Trend | Trigger Level |
|---|---|---|---|
| VIX Regime | 🟡 **Over 20 every session, none over 25 after Wednesday** | 23.81 (-33.7% WoW); VVIX 107.84; VIX/VIX3M **1.000** (backwardation Mon–Wed); total put/call 0.83 | 🟡 >20 | 🔴 >25 |
| Yield Curve | 🟡 Positive, steady | 10Y 4.936% (+2.4 bps; second Friday under 5.00%); 2Y 4.61% Wed (-19 bps W/W); 10Y–2Y ~+33 mixed-day (+24 same-day Wed), 10Y–3M +78 (-1) | 🟡 <0 (inverted) | 🔴 <-50 bps |
| Credit Spreads | 🟡 **Over the line, eight prints, wider** | HY–IG **278 bps** Thu 11/26 (278 on Fri 11/20 and Wed 11/25); HY OAS 377; CCC 1,417; EM 202 | 🟡 HY–IG >250 bps | 🔴 >350 bps |
| Market Breadth | 🟢 **Cleared** | S&P 500 63.5% above 50D (42.7% last week), 59.5% above 200D (45.7%); new highs/lows 11 / 0; RSP -0.31 pts vs. SPY WoW; market-wide 37.6% above 50D | 🟡 <50% above 50D MA | 🔴 <40% |
| Sector Rotation | 🟢 **XLK +1.89 vs. SPY on the week; -10.46 over a month** | All twelve up; SMH +10.00%, XLB +7.88% lead; XLE, XLU, XLP lag | 🟡 XLK -5% vs. SPY | 🔴 XLK -10% |
| Sector Correlation | 🟡 **No flip; all twelve positive, ten higher** | XLE 0.113, XLP 0.168 the only low readings; XLU 0.591 (from 0.345); XLK 0.946 | 🔴 positive → negative flip | — |
| DXY | 🟡 **New 52-week closing high Monday** | 104.01 (+0.19% WoW); 104.32 Monday | 🟡 >102 | 🔴 >105 |
| Geopolitics | 🟢 **Oil under the line; Gulf risk in Brent** | WTI $83.08 (CLF27, Fri settle; facts.json), -0.4%; Houthi strikes on Saudi refineries, Brent January $95.44 (#238); OPEC+ meets Nov 29 | 🟡 Oil >$90 | 🔴 Oil >$100 |
| Credit Risk | 🟡 Spreads wider, CCC widest of the fetch (CDS not sourced) | XLF +4.75% to $57.16, over both averages; EM OAS 202, +18 bps W/W | 🟡 CDS widening | 🔴 Bank stress |
| Policy | 🔴 **Live hiking cycle; December odds ~95% or higher** | Fed 3.75–4.00%; core PCE +0.3% m/m, 3.3% y/y; payrolls 12/4, FOMC 12/8–9, CPI 12/10 | — | — |
| Overall Risk | 🟡 **HIGH CAUTION: equities repaired, credit did not** | — | — | — |

**Weekly Narrative — Overall Assessment:** A four-session holiday week took back more than half of the prior week's loss. The ledger: (1) **SPY rose 5.58% to $728.32**, on more advancers than decliners every session, but finished 0.7% under its 200-day and 3.8% under its 50-day; (2) **VIX fell a third to 23.81**, the week's low, and VIX/VIX3M came back to 1.000 on Friday after three sessions in backwardation; (3) **S&P 500 breadth went from 42.7% to 63.5% above the 50-day**, and new lows went to zero; (4) **high yield widened anyway**: HY OAS 377 (+25 bps), HY–IG 278, CCC 1,417 (both the widest of the fetch), EM 202; (5) **the 10-year held under 5.00%** at 4.936% and the 2-year fell to 4.61% while a December hike stays priced; (6) **all twelve sectors rose, led by last week's losers** (SMH +10.00%, XLB +7.88%, XLK +7.48%); (7) **correlations rose again**, XLK to 0.946; (8) **gold +3.6%** to $3,639.60, **WTI -0.4%** to $83.08 on the January contract, **copper +0.73%**, **Bitcoin +1.82%**; (9) **the dollar made a 52-week closing high** at 104.32 on Monday.

The fragilities: (1) credit widened through a 5.6% equity rally, the opposite of what a durable bottom does; (2) SPY is under both its moving averages and technology is 12% under its 50-day; (3) the rebound had a half day and a holiday in it, so the volume behind it is thin; (4) the Fed is priced to hike on December 9 and payrolls on December 4 come first, with a consensus (90K) already under the 150K flag; (5) market-wide breadth is still under 40% above the 50-day; (6) the Gulf strikes and Sunday's OPEC+ meeting are a supply risk WTI has not priced.

**The Canary Watch verdict:** 🟡 **HIGH CAUTION**, down from ELEVATED. Composition changes: **VIX Regime** goes from red to yellow; **Market Breadth** from yellow to green; **Sector Rotation** from yellow to green; **Credit Spreads**, **Yield Curve**, **Sector Correlation**, **DXY**, **Credit Risk** stay yellow; **Geopolitics** stays green; **Policy** stays red. Of the four strict criteria, **two were met again**: VIX closed above 20 (all four sessions), and HY–IG stayed above 250 bps and widened, to 278. The curve is positive at every maturity, and no correlation flipped from positive to negative. **A new issue was opened this run**; #225 (last week's) is still open. Related: #234–#239 (the sector desks' triggers), #240 (regime flags), #241 (earnings). Watch: (1) Friday's HY–IG print on Monday, and whether it tightens with stocks; (2) SPY's 200-day ($733.34) from below; (3) a VIX close under 20, which would clear the volatility trigger; (4) ISM on Dec 1 and payrolls on Dec 4; (5) the 10-year through 5.00% on a hot wage print; (6) the OPEC+ decision Sunday and Brent over $100.

---

## COUNCIL READ — What This Means for Monday

*(Updated this week: VIX and breadth came off their triggers; credit did not.)*

**Ophelia:** *"Last week I said the number to watch was whether the 10-year could stay under 5% through core PCE. It did: 4.936%, with PCE at +0.3%. That meets one of my two conditions for duration, so I start a third of the add and hold the rest until after payrolls Friday, because a hot wage number is the one print that can take the 10-year back over 5.00% before the Fed. Cash stays high. I do not read a 5.6% bounce on a holiday week as the all-clear."*

**Marky:** *"My conditions were the ratio under one and a day with more up than down. I got four days of advancers and a ratio of exactly 1.000 on a half day. I take the freeze off, but I do not add size: VIX is still over 20 and SPY is under its 200-day. I add only on a VIX close under 20 or SPY back over $733. Until then, this is a rebound in a correction."*

**Cecil:** *"Stocks went up 5.6% and high yield widened 25 basis points. That is the warning, not the bounce. I stay at zero in high yield and keep the IG duration. I want to see HY–IG back under 250 before I believe this rally; Monday's Friday print is the first test."*

---

## SOURCES & REFERENCES

- Yahoo Finance (yfinance, single fetch 2026-11-28 ~19:48 ET): VIX, VIX3M, VVIX, SPY, RSP, 12 sector ETFs, Treasury yield proxies (^IRX/^FVX/^TNX), DXY (DX-Y.NYB), FX (EURUSD=X, JPY=X, GBPUSD=X), copper (HG=F), Bitcoin (BTC-USD), bond ETFs (HYG, LQD, TLT, IEF). "The fetch" for highs and lows means daily bars from 2025-08-01
- data/market_state.json (Universe & Data Feed Builder, run 2026-11-28 09:25–09:45 ET): as_of 2026-11-27. WTI $83.08 (CLF27) and gold $3,639.60 (GCZ26) in facts.json are taken from it, with their d1w / d4w changes; CL=F and GC=F were not used
- CBOE: official VIX daily history (cdn.cboe.com VIX_History.csv), Fri 2026-11-27 close 23.81, exact match on every session; daily options market statistics (cdn.cboe.com daily_options) for total / equity / index / SPX put/call ratios, 10/23–11/27
- FRED (St. Louis Fed): the runner's own connection timed out (Python urllib and curl, 20–25 second limits, one retry). All nine series were fetched through a second network path during the run. Live on this page: DGS2 (4.61%, Wed 11/25; source of the 2Y row and facts.json ust_2y), DGS10 / DGS3MO (cross-checks, through Wed 11/25), BAMLH0A0HYM2 / BAMLC0A0CM / BAMLEMCBPIOAS / BAMLH0A3HYC through Thu 11/26 (series read from Oct 5), T10YIE through Fri 11/27, VIXCLS through Thu 11/26
- Federal Reserve: fed funds range and stance in facts.json unchanged (no meeting this week); `next_macro_gate` rolled forward to payrolls week, the December FOMC and November CPI from wiki/economic-calendar.md (updated 2026-11-28)
- Breadth: S&P 500 constituent closes via Yahoo (502 of 503 members with a Fri print; constituent list from Wikipedia's S&P 500 table), cross-checked against Finviz Elite (`finviz_elite breadth --json`, S&P 500 and market universes, fetched 2026-11-29 00:57 UTC); market-wide NYSE + Nasdaq + AMEX counts from the same Finviz Elite run. Only derived counts and percentages are published
- Internal desk cross-references, used for every news item on this page; none was re-sourced by this run: wiki/economic-calendar.md (core PCE, hike odds, Huang reinstatement, Beijing pledge, next week's schedule), the sector desks' pages and trigger issues (Brent, Houthi strikes, OPEC+ date)
- GitHub issues cross-referenced this run: #225, #234, #235, #236, #237, #238, #239, #240, #241. **A new Canary issue was opened this run** for the two strict criteria met (VIX above 20; HY–IG above 250 bps)

---

*Last updated by Saturday Research Crew: 2026-11-28 (single-agent run, Saturday evening; all market data as of Fri 2026-11-27 closes, a half session after Thanksgiving; macro/facts.json regenerated from the same fetch; breadth live from S&P 500 constituents with a Finviz Elite cross-check; put/call live from CBOE; FRED series live via a second network path after the runner's connection timed out; WTI and gold from the 2026-11-27 feed)*
*Next update: Every Saturday 7:39 PM ET*
*Data sources: Yahoo Finance (yfinance), data/market_state.json (feed), CBOE, FRED, Finviz Elite, Federal Reserve*
