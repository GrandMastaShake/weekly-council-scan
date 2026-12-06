# Wiki — Canary Watch

> **The Early Warning System for the Market Consciousness Orchestra**
>
> *"The canary does not predict the mine collapse. It simply dies first. Watch the canary."* — Marky

> **Truth layer:** every macro number on this page equals `macro/facts.json` (generated 2026-12-05, same fetch, commit 67cf40a, pushed 19:50 ET ahead of Synthesis). Week ending Friday 2026-12-04 closes, five full sessions. `truth_check --facts` before push: **27 ok / 0 warn / 1 fail / 0 skip**. The one fail is Bitcoin: facts.json carries the **Fri 12/4 UTC bar ($45,358)**, the value of record, and the checker compared it with Saturday's live bar ($43,079, -5.0%), one hundredth of a point over the 5% tolerance. Bitcoin kept falling after Friday; the Friday value stays.

> **Run note: on time.** Saturday run from 19:47 ET. **WTI and gold are from the 2026-12-04 feed** (`data/market_state.json`), not stale. **FRED timed out from the runner's own connection again** (tenth week); all nine series were fetched through a second network path and the values used are the ones that path returned. FRED's Treasury and ICE credit series are posted through **Thu 12/3**; T10YIE through Fri 12/4. **Friday is not in the credit or 2-year rows.** **No row on this page is stale.** Finviz Elite breadth ran cleanly and agrees with the constituent compute within 0.2 pts on both moving-average gauges.

---

## VOLATILITY REGIME

| Metric | Current | 1W Ago | 1M Ago | Regime |
|---|---|---|---|---|
| VIX | **21.67** | 23.81 | 28.18 | 🟡 **Under 20 for three sessions, then back over on Friday: 21.96 / 19.26 / 18.38 / 18.46 / 21.67** |
| VIX 20-Day MA | ~23.19 | ~23.82 | — | — |
| VIX Trend | **-9.0% WoW** | — | — | — |
| VIX3M (term structure) | 22.54 (VIX/VIX3M **0.961**) | 23.82 (1.000) | 25.55 (1.103) | 🟢 **Contango every session: 0.970 / 0.927 / 0.908 / 0.909 / 0.961** |
| Implied SPY Move (30D) | ~±6.3% | ~±6.9% | — | — |
| VVIX (VIX of VIX) | **101.44** | 107.84 | 134.99 | 🟡 **100.91 / 89.93 / 86.95 / 88.18 / 101.44; +13 pts Friday** |
| Total Put/Call Ratio (CBOE) | 0.91 (5D avg 0.86) | 0.83 (4-session avg 0.93) | 1.06 | 🟢 **0.89 / 0.88 / 0.81 / 0.80 / 0.91; no close over 1.00** |
| Equity Put/Call Ratio (CBOE) | 0.64 (5D avg 0.56) | 0.58 (4-session avg 0.59) | 0.89 | 🟢 **0.57 / 0.56 / 0.55 / 0.47 / 0.64; Thursday's 0.47 is complacent, Friday's jump is the payrolls hedge** |

> *Source note: VIX prints vary by vendor — discrepancies of ~2–3 pts are common across quote sources (delayed feeds, spot vs. VX futures, stale prints). Canonical reference: CBOE official close / FRED VIXCLS. This week the Friday close was cross-checked against the **CBOE official daily history file (VIX_History.csv): Fri 2026-12-04 close 21.67, high 22.42, low 18.98**, an exact match for Yahoo ^VIX on every session. **FRED VIXCLS** is posted through Thu 12/3 and agrees on Mon–Thu. 1M column is Thu 11/05 (20 sessions back). **Put/call ratios** are from CBOE's official daily market statistics file (cdn.cboe.com daily_options), Fri 2026-12-04 vs. Fri 2026-11-27 and Thu 2026-11-05; this week's average is five sessions, last week's four. Index put/call 1.08 Friday (5D avg 1.03, from 1.11). SPX + SPXW + SPXO 1.20 Friday (avg 1.11, from 1.13).*

**Marky Interpretation:** I said I would add only on a VIX close under 20. I got three of them, Tuesday to Thursday, the first since Nov 13, before the Nov 16–20 selloff, and the term structure went back into contango on every session. Then payrolls printed **-6K** and VIX closed Friday at **21.67**, back over the line, with VVIX up 13 points in a day. That is a reflex, not a regime: the curve stayed in contango (0.961) and total put/call never crossed 1.00. The volatility trigger is still yellow because Friday closed over 20, but it is the weakest yellow since this started.

---

## YIELD CURVE

| Maturity | Yield | 1W Change | 1M Change | Implication |
|---|---|---|---|---|
| 13-Week (T-Bill) | **4.218%** | +0.065% | +0.231% (vs. 3.987% on 11/05) | 🟡 **52-week closing high; closes 4.147 / 4.207 / 4.215 / 4.213 / 4.218. FOMC Dec 9, +25bp priced (pre-payrolls FedWatch 91.5% for 25bp, 8.5% for 50bp; wiki/economic-calendar.md)** |
| 2-Year | **4.86%** (FRED DGS2, Thu 12/3 — see note) | **+0.25%** (vs. 4.61% Wed 11/25) | — | **4.69 / 4.74 / 4.84 / 4.86 / 4.86 (Fri 11/27–Thu 12/3); Friday 12/4 not yet posted** |
| 5-Year | 4.859% | +0.113% | +0.251% | Closes 4.756 / 4.887 / 4.919 / 4.923 / 4.859 |
| **10-Year** | **5.022%** | **+0.086%** | +0.185% | 🟡 **Back over 5.00% (four of five closes): 4.923 / 5.054 / 5.076 / 5.076 / 5.022; -5.4 bps on payrolls Friday** |
| **10Y–2Y Spread** | **~+16 bps** (Fri 10Y vs. Thu 2Y — see note) | -17 bps vs. last week's +33 | — | **Mixed-day number; same-day Thursday basis +22 (+24 a week earlier)** |
| **10Y–5Y Spread** | **~+16.3 bps** | -2.7 bps (was +19.0) | — | Flatter |
| **10Y–3M Spread** | **~+80 bps** | +2 bps (was +78) | — | **Unchanged in substance** |

> *2Y source: FRED DGS2, Thu 2026-12-03 (latest posted print; Friday not yet posted), so the 10Y–2Y spread in facts.json pairs Friday's 10Y with Thursday's 2Y. Same-day Thursday (FRED DGS10 5.08% vs. DGS2 4.86%) the spread is +22. Last week's mixed-day +33 paired Friday's 10Y with Wednesday's 2Y; Fri 11/27 has since posted at DGS2 4.69% / DGS10 4.94%, +25 same-day. ^IRX is a discount-basis T-bill yield; FRED's constant-maturity 3M (DGS3MO) was 4.34% Thursday, about 12 bps higher. This page and facts.json use ^IRX for series continuity.*

**Ophelia Interpretation:** The bond rally is over. The 10-year went back over **5.00%** Monday on a 57.4 Chicago PMI and stayed there through the ISMs and JOLTS; a **-6K** payroll print took only 5.4 bps off it, to **5.022%**. The front end moved more: the 2-year rose **25 bps to 4.86%** and the 3-month bill made a 52-week closing high at **4.218%**. The bond market read the week as "the Fed hikes Wednesday regardless," and the curve flattened. The 10Y breakeven fell to **2.11%** (T10YIE, Fri 12/4), so the real 10-year is about **2.91%**, from ~2.79%: this was a real-rate rise, not inflation fear. No maturity is inverted. The 10-year is 22.8 bps under the 5.25% crisis line.

**Yield Curve Regime:** 🟡 **Positive but flattening; the 10-year back over 5.00%.** Next gates: **FOMC decision Dec 9 (+25bp to 4.00–4.25% priced); November CPI Dec 10 (consensus core +0.2%); 3Y/10Y/30Y auctions Dec 7, 8, 10.**

---

## CREDIT SPREADS

> *OAS rows are FRED's **Thu 2026-12-03** prints, with Thu 11/26 as the week-ago column and Thu 10/29 as the month-ago column. **Friday Dec 4 is not in these rows.** Last week's open question is answered: Friday Nov 27 posted at **HY 368, IG 97, HY–IG 271**, tighter than Wednesday. HYG and LQD are live Friday closes.*

| Spread | Current | 1W Ago | 1M Ago | Regime |
|---|---|---|---|---|
| HY OAS (ICE BofA US HY, BAMLH0A0HYM2) | **348 bps** (Thu 12/3) | 377 bps | 326 bps | 🟡 **368 / 360 / 351 / 348 / 348 since Fri 11/27; -29 bps** |
| IG OAS (ICE BofA US Corp, BAMLC0A0CM) | 93 bps (Thu 12/3) | 99 bps | 89 bps | 🟢 **97 / 96 / 95 / 94 / 93** |
| **HY–IG Spread** | **255 bps** (Thu 12/3) | 278 bps | 237 bps | 🟡 **Still OVER 250, thirteen prints running (from 11/17): 271 / 264 / 256 / 254 / 255; five bps from clearing** |
| EM Corporate OAS (BAMLEMCBPIOAS) | 186 bps (Thu 12/3) | 202 bps | 173 bps | 🟡 **195 / 190 / 186 / 185 / 186; back under 200** |
| CCC & Lower OAS (ICE BofA, BAMLH0A3HYC) | **1,350 bps** (Thu 12/3) | 1,417 bps | 1,325 bps | 🟡 **1,409 / 1,371 / 1,353 / 1,346 / 1,350; -67 bps off the fetch's widest** |
| **HYG Price** | **$76.35** | **$76.61** | $77.28 (11/05) | 🟡 **-0.34%; spreads tightened but rates rose** |
| **LQD Price** | **$103.24** | **$104.00** | $104.66 (11/05) | 🟡 **-0.73%; duration loss from the 10-year** |

**Cecil Interpretation:** Last week I asked for high yield to tighten with stocks. It tightened without them: SPY was flat on the week and **HY OAS came in 29 bps to 348**, CCC 67 bps to 1,350, EM back under 200. **HY–IG is 255**, still over the 250 line for a thirteenth print, but it closed every day tighter than the week before. HYG and LQD fell anyway, because the 10-year rose 8.6 bps: the price loss is rates, not credit. I am not at zero risk any more in my read, but I do not call it clear until HY–IG prints under 250.

**Credit Regime:** 🟡 **Over the line, narrowing.** HY–IG 255 on Dec 3; HY OAS 348; CCC 1,350. Friday's payrolls-day print posts Monday.

---

## MARKET BREADTH

> *S&P 500 rows are computed from the daily closes of the 503 constituents (Yahoo, list from Wikipedia's S&P 500 table; 50D/200D = simple MA of closes, 500 / 498 members with full history; a new high/low means the day's high/low reached the trailing 252-session extreme). They are cross-checked against **Finviz Elite** (`finviz_elite breadth`, S&P 500 universe, 503 members), which shows 279 advancers / 223 decliners (277 / 223 here), 322 members above the 50-day (**64.02%** vs. **64.0%** here), 301 above the 200-day (**59.84%** vs. **60.0%**), and 30 new highs / 2 new lows (28 / 3 here); every gap is within 0.2 pts or two names. Market-wide rows are Finviz's NYSE + Nasdaq + AMEX stock totals for Friday (5,558 stocks, ETFs and funds excluded). The 1W comparison is last Friday recomputed on today's member list (63.2%; published 63.5%); the 1M comparison is Thu 11/05, 20 sessions back.*

| Metric | Current | 5D Avg | 20D Avg | Regime |
|---|---|---|---|---|
| S&P 500 Advance/Decline (Fri) | **1.24** (277 up / 223 down) | 1.15 | 1.66 | 🟢 **Advancers 188 / 253 / 323 / 258 / 277; more up than down four of five days, including payrolls Friday** |
| Market-wide Advance/Decline (Fri, Finviz) | 0.75 (2,280 up / 3,039 down) | — | — | 🟡 **From 3.52 a week ago** |
| S&P 500 New 52-Week Highs | **28** | 14.2 | 10.4 | 🟢 **8 / 6 / 15 / 14 / 28; most since early November** |
| S&P 500 New 52-Week Lows | **3** | 1.2 | 5.4 | 🟢 **0 / 0 / 0 / 3 / 3** |
| Market-wide New Highs / Lows (Fri, Finviz) | 204 / 188 | — | — | 🟡 **From 120 / 101; still roughly even** |
| **S&P 500 % Above 50D MA** | **64.0%** (1W 63.2%, 1M 62.2%) | 63.3% | 61.3% | 🟢 **Over 50% all week: 62.0 / 62.6 / 63.8 / 64.0 / 64.0** |
| **S&P 500 % Above 200D MA** | **60.0%** (1W 59.2%, 1M 58.2%) | 59.4% | 57.5% | 🟢 **+0.8 pts on the week** |
| Market-wide % Above 50D / 200D (Fri, Finviz) | 39.8% / 36.5% | — | — | 🔴 **From 37.6% / 36.2%; 0.2 pts under 40%** |
| Equal-Weight (RSP) vs. Cap-Weight (SPY), 1W | **+0.67 pts** (RSP +0.64% vs. SPY -0.03%) | — | 1M: **+3.46 pts** | 🟢 **Equal weight led; the index was held back by its largest names** |
| Sector ETFs above own 50D MA | **9 of 12** (all but XLK, SMH, XLE) | — | — | 🟢 **From 7; XLI and XLC crossed** |

**Marky Interpretation:** The index went nowhere and the stocks inside it went up. **SPY -0.03%, RSP +0.64%**; 64.0% of members above the 50-day, 60.0% above the 200-day, and new highs climbed to **28** on the day payrolls printed -6K. That is breadth holding last week's repair while the mega-cap technology names (#250) took the index down Friday. SPY itself is **0.9% under its 200-day ($734.65)**, 3.4% under its 50-day ($753.89) and 6.5% under the October 6 closing high. Market-wide, 39.8% of stocks are above the 50-day: almost back to the 40% line, not over it.

**Breadth Regime:** 🟢 **Clear for a second week.** S&P 500 % above 50D (64.0%) is well over the 50% line. Market-wide gauges stay red by 0.2 pts.

---

## SECTOR CORRELATION MATRIX

*30-day rolling correlation of daily returns vs. SPY (30-calendar-day window, 21 sessions 2026-11-05 → 2026-12-04; the 1W-ago column is last week's published window ending 2026-11-27, which this fetch reproduces to three decimals for all twelve)*

| Sector | ETF | vs. SPY Correlation | 1W Ago | Regime |
|---|---|---|---|---|
| 🖥️ Technology | XLK | **0.964** | 0.946 | 🔥 **High beta** |
| ⚙️ Industrials | XLI | **0.963** | 0.888 | 🔥 **High beta (+0.075)** |
| 💻 Semiconductors | SMH | **0.934** | 0.902 | 🔥 **High beta** |
| 🛍️ Consumer Discretionary | XLY | **0.924** | 0.858 | 🔥 **High beta** |
| ⛏️ Materials | XLB | **0.814** | 0.767 | 🔥 **High beta** |
| 🏦 Financials | XLF | **0.809** | 0.749 | 🔥 **High beta** |
| 📡 Communication Services | XLC | **0.805** | 0.817 | 🔥 **High beta** |
| ⚡ Utilities | XLU | **0.680** | 0.591 | 🟡 **Moderate, rising** |
| 🏠 Real Estate | XLRE | **0.594** | 0.600 | 🟡 **Moderate** |
| 🏥 Healthcare | XLV | **0.426** | 0.521 | 🟡 **Moderate, falling (-0.095)** |
| ⛽ Energy | XLE | **0.397** | 0.113 | 🟡 **Moderate (+0.284)** |
| 🍞 Consumer Staples | XLP | **0.074** | 0.168 | 🟡 **Low, near zero** |

**Ophelia Interpretation:** **Nine of twelve rose**, and seven are now over 0.80. The window has dropped the early-November sessions and is now all selloff and rebound, one market moving together. The big change is energy: **XLE went from 0.113 to 0.397** as the Gulf-supply story faded from the tape and oil stopped moving on its own (WTI +0.1% on the week). Staples went the other way, to **0.074**, and healthcare eased to 0.426.

**The key insight:** a 0.96 correlation for XLK and XLI means the index, technology and industrials are one trade. The only real diversifier left inside equities is staples, and it is within a few hundredths of zero.

**Alert:** No strict-criterion flip (positive → negative) this week. All twelve are positive; **XLP at 0.074 is the one to watch** for a flip next week.

---

## SECTOR ROTATION FLOW

*1-Day / 1-Week / 1-Month performance vs. SPY (1D = Fri 12/4 vs. Thu 12/3; 1W = Fri-to-Fri; 1M = 21 sessions from 2026-11-04). SPY: -1.50% / -0.03% / -5.05%.*

| Sector | ETF | 1D vs. SPY | 1W vs. SPY | 1M vs. SPY | Rotation Signal |
|---|---|---|---|---|---|
| ⚙️ Industrials | XLI | +0.54% | **+3.11%** | +5.75% | 🟢 **+3.07%; back over its 50D ($167.49), $2.34 under its 200D** |
| ⛽ Energy | XLE | +1.63% | +2.04% | +4.09% | 🟡 **+2.01%; still under its 50D ($64.40)** |
| ⚡ Utilities | XLU | +0.96% | +1.59% | +6.89% | 🟢 **+1.55%; back over its 200D ($44.28)** |
| ⛏️ Materials | XLB | +2.25% | +0.88% | +2.62% | 🟢 **+0.84%; over both averages** |
| 🏥 Healthcare | XLV | +3.07% | +0.67% | +2.79% | 🟢 **+0.64%; +1.57% Friday, the best sector on payrolls day** |
| 📡 Communication Services | XLC | +0.95% | +0.54% | +7.98% | 🟡 **+0.51%; over its 50D by 44 cents** |
| 🏠 Real Estate | XLRE | +2.57% | +0.53% | +3.37% | 🟢 **+0.50%; over both averages** |
| 🖥️ Technology | XLK | -2.26% | +0.45% | -3.84% | 🟡 **+0.41%, but -3.76% Friday (#250); 10% under its 50D** |
| 💻 Semiconductors | SMH | -4.55% | +0.20% | -7.54% | 🟡 **+0.17%, -6.0% Friday on NVIDIA's 10-Q delay (#250, #251)** |
| 🛍️ Consumer Discretionary | XLY | +0.82% | +0.02% | +3.11% | 🟡 **Flat; over both averages** |
| 🍞 Consumer Staples | XLP | +2.50% | -0.03% | +5.79% | 🟡 **Flat** |
| 🏦 Financials | XLF | +1.24% | **-1.21%** | +0.41% | 🟡 **-1.24%, the only real loser; still over both averages** |

**Ophelia Interpretation:** **A flat index hid a rotation.** Industrials led (+3.07%), energy and utilities followed, and on Friday every sector except technology and semiconductors beat SPY: the -1.50% index day was **XLK -3.76% and SMH -6.0%**, on NVIDIA missing its 10-Q deadline and a report on OpenAI's revenue (#250, #251). Healthcare, staples and real estate were up 1–2% the same day. **The XLK leadership trigger is not crossed**: +0.45 vs. SPY on the week, and the month improved from -10.46 to **-3.84** as the November selloff rolled out of the window. Financials were the week's laggard (-1.24%) with the curve flattening.

**The risk:** technology is 10% under its 50-day and semiconductors 16% under theirs, and they are still the index's largest weights. If the leadership does not come back, the equal-weight breadth can only carry SPY sideways.

---

## CROSS-ASSET SIGNALS

| Asset | Level | 1W Change | 1M Change | Implication |
|---|---|---|---|---|
| DXY (US Dollar Index) | **104.90** (Yahoo DX-Y.NYB) | +0.86% | +3.30% | 🟡 **New 52-week closing high 105.04 Thursday, over the 105 red line for one close; closes 104.39 / 104.72 / 104.84 / 105.04 / 104.90** |
| EUR/USD | 1.0813 | -1.45% | -3.75% | 🟡 **Lower every day; new fetch low** |
| USD/JPY | 160.935 | +1.04% | +1.63% | 🟡 **Over 160 from Wednesday** |
| GBP/USD | 1.2966 | -1.08% | -3.79% | 🟡 **Under 1.30** |
| WTI Crude | **$83.15 (CLF27 settle, as_of 2026-12-04)** | **+0.1%** (feed, same contract) | **-8.5%** (feed, 4W) | 🟢 **Flat; under $85** |
| Gold | **$3,756.40 (GCZ26 settle, as_of 2026-12-04)** | **+3.2%** (feed) | **-7.6%** (feed, 4W) | 🟡 **A second up week; still under the pre-selloff level** |
| Copper | $5.5780/lb (HG=F front month) | +1.11% | -10.74% | 🟡 **5.46 → 5.62 Thursday, 5.58 Friday** |
| Bitcoin | **$45,358** (Fri 12/4 UTC close) | **-24.23%** | **-40.27%** | 🔴 **New fetch low, $13,201 under the prior low close ($58,559, Jun 30): 59,536 / 59,622 / 58,868 / 52,761 / 45,358; $43,079 on Saturday's bar** |
| HY Bonds (HYG) | $76.35 | -0.34% | -1.20% | 🟡 **Spreads tighter, rates higher** |
| IG Bonds (LQD) | $103.24 | -0.73% | -1.36% | 🟡 **Rate loss** |
| Long Treasuries (TLT) | $80.51 | -0.94% | -1.73% | 🟡 **Gave back the November gain** |
| TIPS Breakeven (10Y) | 2.11% (FRED T10YIE, Fri 12/4) | -0.04 pts | — | 🟡 **Under last week's fetch low (2.12); real 10Y ~2.91%** |

> *DXY from Yahoo's ICE DXY series (DX-Y.NYB), carried in macro/facts.json at 104.90 (tolerance 1%). 1W changes use this run's Yahoo fetch for both endpoints; 1M is vs. Thu 11/05. **FX daily bars:** per macro/README.md, Yahoo's daily bar for a pair closes near its open until the provider replaces it; facts.json carries the Fri 12/4 daily bars (160.935, 1.0813). **WTI and gold (feed contract):** facts.json carries WTI $83.15 (CLF27, yahoo:CLF27.NYM) and gold $3,756.40 (GCZ26, yahoo:GCZ26.CMX), as_of 2026-12-04, from `data/market_state.json`; both passed `truth_check --facts` against the contracts' own bars. The continuous symbols CL=F and GC=F were not used. Weekly and 4-week changes are the feed's own (d1w / d4w). The feed job's Finviz cross-check shows @GC at $3,820.10, 1.7% over the feed's December settlement: December gold is in its delivery month and Finviz is probably on the next active contract; report only. **Bitcoin:** the Fri 12/4 UTC daily bar is present ($45,358, same value and as_of in facts.json); Saturday's bar is lower and is not used. No cause for the Bitcoin move was sourced by this run.*

**Ophelia Interpretation:** **Two stories, and they do not fit together.** The dollar and rates say tight money: **DXY made a 52-week closing high at 105.04** Thursday, the yen went through 160, the 10-year back over 5%, real yields up 12 bps. Credit says calm: high yield tightened 29 bps. And **Bitcoin fell 24% in a week to $45,358**, a new low on the fetch by $13,000, most of it on Thursday and Friday, with nothing else on this page moving that way. Gold rose a second week (+3.2%) and WTI was flat at $83.15. A 24% fall in the most speculative liquid asset while spreads tighten is either a crypto-specific event or the first sign of a deleveraging that has not reached credit yet; I do not know which, and this run did not source a cause.

**The risk:** a strong dollar and real yields near 2.9% are the conditions under which speculative assets break first. Bitcoin may be the canary for the canary.

---

## CANARY WATCH TRIGGER BOARD

| Signal | Status | Trend | Trigger Level |
|---|---|---|---|
| VIX Regime | 🟡 **Three closes under 20, Friday back over** | 21.67 (-9.0% WoW); VVIX 101.44; VIX/VIX3M **0.961** (contango all week); total put/call 0.91 | 🟡 >20 | 🔴 >25 |
| Yield Curve | 🟡 Positive, flattening | 10Y 5.022% (+8.6 bps; back over 5.00%); 2Y 4.86% Thu (+25 bps); 10Y–2Y ~+16 mixed-day (+22 same-day Thu), 10Y–3M +80 (+2) | 🟡 <0 (inverted) | 🔴 <-50 bps |
| Credit Spreads | 🟡 **Over the line, narrowing** | HY–IG **255 bps** Thu 12/3 (thirteenth print over 250; 271 on Fri 11/27); HY OAS 348 (-29); CCC 1,350; EM 186 | 🟡 HY–IG >250 bps | 🔴 >350 bps |
| Market Breadth | 🟢 **Clear** | S&P 500 64.0% above 50D, 60.0% above 200D; new highs/lows 28 / 3; RSP +0.67 pts vs. SPY WoW; market-wide 39.8% above 50D | 🟡 <50% above 50D MA | 🔴 <40% |
| Sector Rotation | 🟢 **XLK +0.45 vs. SPY on the week; -3.84 over a month** | XLI, XLE, XLU lead; XLF lags; XLK -3.76% and SMH -6.0% Friday | 🟡 XLK -5% vs. SPY | 🔴 XLK -10% |
| Sector Correlation | 🟡 **No flip; all twelve positive, nine higher** | XLP **0.074** the lowest; XLE 0.397 (from 0.113); XLK 0.964 | 🔴 positive → negative flip | — |
| DXY | 🟡 **52-week closing high 105.04 Thursday** | 104.90 (+0.86% WoW) | 🟡 >102 | 🔴 >105 |
| Geopolitics | 🟢 **Oil under the line** | WTI $83.15 (CLF27, Fri settle; facts.json), +0.1% | 🟡 Oil >$90 | 🔴 Oil >$100 |
| Credit Risk | 🟡 Spreads narrowing, CCC off its widest (CDS not sourced) | XLF -1.24% to $56.45, over both averages; EM OAS 186, -16 bps W/W | 🟡 CDS widening | 🔴 Bank stress |
| Policy | 🔴 **Live hiking cycle; +25bp priced for Dec 9** | Fed 3.75–4.00%; payrolls -6K, UR 4.0%; ISMs 55.4 / 55.8; CPI 12/10 | — | — |
| Overall Risk | 🟡 **HIGH CAUTION: equities and credit calmer, rates, dollar and Bitcoin not** | — | — | — |

**Weekly Narrative — Overall Assessment:** A flat week for the index with a lot underneath it. The ledger: (1) **SPY -0.03% to $728.08**, up four days to $739 and down 1.50% Friday on payrolls and NVIDIA; still 0.9% under its 200-day; (2) **VIX closed under 20 three times** (Tue–Thu), the first since Nov 13, before the Nov 16–20 selloff, then **21.67** Friday; term structure in contango all week; (3) **breadth held**: 64.0% of S&P members above the 50-day, 28 new highs Friday, equal weight +0.67 pts over cap weight; (4) **credit tightened**: HY OAS 348 (-29 bps), HY–IG 255, CCC 1,350, but HY–IG is still over 250; (5) **the 10-year went back over 5.00%** (5.022%) and the 2-year rose 25 bps to 4.86%; real 10-year ~2.91%; (6) **payrolls -6K** against +90K, with unemployment down to 4.0% and both ISMs over 55 (wiki/economic-calendar.md); (7) **industrials led, technology and semiconductors broke Friday** (XLK -3.76%, SMH -6.0%; #250); (8) **correlations rose again**, XLK 0.964, XLI 0.963, while staples fell to 0.074; (9) **the dollar made a 52-week closing high** (105.04 Thursday), **gold +3.2%**, **WTI flat**, **copper +1.11%**; (10) **Bitcoin -24.23% to $45,358**, a new low on the fetch.

The fragilities: (1) the Fed is priced to hike on December 9 into a -6K payroll print, with CPI the next morning; (2) the 10-year is back over 5% and the dollar at a one-year high, and real yields rose 12 bps; (3) Bitcoin's 24% fall is unexplained on this page and the kind of move that precedes deleveraging elsewhere; (4) technology, the index's largest weight, is 10% under its 50-day and broke again Friday; (5) HY–IG has not closed under 250; (6) market-wide breadth is still under 40% above the 50-day.

**The Canary Watch verdict:** 🟡 **HIGH CAUTION**, unchanged. Composition: **VIX Regime**, **Yield Curve**, **Credit Spreads**, **Sector Correlation**, **DXY**, **Credit Risk** stay yellow; **Market Breadth**, **Sector Rotation**, **Geopolitics** stay green; **Policy** stays red. Of the four strict criteria, **two were met again**: VIX closed above 20 (Monday 21.96 and Friday 21.67), and HY–IG stayed above 250 bps (255, narrowing). The curve is positive at every maturity, and no correlation flipped from positive to negative. **A new issue was opened this run**; #242 (last week's) is still open. Related: #250 (technology), #251 (regime flags), #252 (earnings). Watch: (1) the FOMC on Dec 9 and the dots; (2) CPI on Dec 10 with the 10-year over 5.00%; (3) HY–IG under 250, which would clear the credit trigger; (4) a VIX close under 20 that holds; (5) Bitcoin, and whether its fall shows up in high yield; (6) XLP's correlation with SPY going negative; (7) DXY over 105 on a close.

---

## COUNCIL READ — What This Means for Monday

*(Carried from 2026-11-28, unchanged: no major regime shift this week. The strict criteria met are the same two as last week, and no trigger changed color.)*

**Ophelia:** *"Last week I said the number to watch was whether the 10-year could stay under 5% through core PCE. It did: 4.936%, with PCE at +0.3%. That meets one of my two conditions for duration, so I start a third of the add and hold the rest until after payrolls Friday, because a hot wage number is the one print that can take the 10-year back over 5.00% before the Fed. Cash stays high. I do not read a 5.6% bounce on a holiday week as the all-clear."*

**Marky:** *"My conditions were the ratio under one and a day with more up than down. I got four days of advancers and a ratio of exactly 1.000 on a half day. I take the freeze off, but I do not add size: VIX is still over 20 and SPY is under its 200-day. I add only on a VIX close under 20 or SPY back over $733. Until then, this is a rebound in a correction."*

**Cecil:** *"Stocks went up 5.6% and high yield widened 25 basis points. That is the warning, not the bounce. I stay at zero in high yield and keep the IG duration. I want to see HY–IG back under 250 before I believe this rally; Monday's Friday print is the first test."*

---

## SOURCES & REFERENCES

- Yahoo Finance (yfinance, single fetch 2026-12-05 ~19:48 ET): VIX, VIX3M, VVIX, SPY, RSP, 12 sector ETFs, Treasury yield proxies (^IRX/^FVX/^TNX), DXY (DX-Y.NYB), FX (EURUSD=X, JPY=X, GBPUSD=X), copper (HG=F), Bitcoin (BTC-USD), bond ETFs (HYG, LQD, TLT, IEF). "The fetch" for highs and lows means daily bars from 2025-08-01
- data/market_state.json (Universe & Data Feed Builder, run 2026-12-05 09:25–09:40 ET): as_of 2026-12-04. WTI $83.15 (CLF27) and gold $3,756.40 (GCZ26) in facts.json are taken from it, with their d1w / d4w changes; CL=F and GC=F were not used
- CBOE: official VIX daily history (cdn.cboe.com VIX_History.csv), Fri 2026-12-04 close 21.67, exact match on every session; daily options market statistics (cdn.cboe.com daily_options) for total / equity / index / SPX put/call ratios, 11/04–12/04
- FRED (St. Louis Fed): the runner's own connection timed out (Python urllib, 15-second limit). All nine series were fetched through a second network path during the run. Live on this page: DGS2 (4.86%, Thu 12/3; source of the 2Y row and facts.json ust_2y), DGS10 / DGS3MO (cross-checks, through Thu 12/3), BAMLH0A0HYM2 / BAMLC0A0CM / BAMLEMCBPIOAS / BAMLH0A3HYC through Thu 12/3 (and Thu 10/29 for the month-ago column), T10YIE through Fri 12/4, VIXCLS through Thu 12/3
- Federal Reserve: fed funds range and stance in facts.json unchanged (no meeting this week); `next_macro_gate` rolled forward to the December FOMC and November CPI from wiki/economic-calendar.md (updated 2026-12-05)
- Breadth: S&P 500 constituent closes via Yahoo (503 members; constituent list from Wikipedia's S&P 500 table), cross-checked against Finviz Elite (`finviz_elite breadth --json`, S&P 500 and market universes, fetched 2026-12-06 00:51 UTC); market-wide NYSE + Nasdaq + AMEX counts from the same Finviz Elite run. Only derived counts and percentages are published
- Internal desk cross-references, used for every news item on this page; none was re-sourced by this run: wiki/economic-calendar.md (payrolls, ISMs, FedWatch, next week's schedule), the technology desk's trigger issue (NVIDIA 10-Q, OpenAI report)
- GitHub issues cross-referenced this run: #242, #250, #251, #252. **A new Canary issue was opened this run** for the two strict criteria met (VIX above 20; HY–IG above 250 bps)

---

*Last updated by Saturday Research Crew: 2026-12-05 (single-agent run, Saturday evening; all market data as of Fri 2026-12-04 closes; macro/facts.json regenerated from the same fetch; breadth live from S&P 500 constituents with a Finviz Elite cross-check; put/call live from CBOE; FRED series live via a second network path after the runner's connection timed out; WTI and gold from the 2026-12-04 feed)*
*Next update: Every Saturday 7:39 PM ET*
*Data sources: Yahoo Finance (yfinance), data/market_state.json (feed), CBOE, FRED, Finviz Elite, Federal Reserve*
