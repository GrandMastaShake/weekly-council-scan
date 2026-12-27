# Wiki — Canary Watch

> **The Early Warning System for the Market Consciousness Orchestra**
>
> *"The canary does not predict the mine collapse. It simply dies first. Watch the canary."* — Marky

> **Truth layer:** every macro number on this page equals `macro/facts.json` (generated 2026-12-26, same fetch, commit 1e6a7e2, pushed 19:55 ET Saturday, before Synthesis). **Holiday week: four sessions ended Thursday 2026-12-24 (half day); markets were closed Friday Dec 25.** "Current" means the Thursday close and "1W" means against the Friday 2026-12-18 close. `truth_check --facts` before push: **26 ok / 0 warn / 0 fail / 2 skip** (the two skips are WTI and gold, marked stale).

> **Run note: on time, with TWO STALE ROWS: WTI and gold.** The feed wrote no file for this week: its writer refused Friday 2026-12-25 because there is no bar for a market holiday, so `data/market_state.json` is still as_of 2026-12-18 (cron.log, feed END line, 2026-12-26). **WTI $81.25 (CLF27) and gold $3,659.10 (GCZ26) are last week's settlements and are marked ⚠️ STALE.** CL=F and GC=F were not used. **Last week's credit gap is closed:** FRED again closed the connection from the runner, but every series came through the browser, including the HY, IG and EM prints from Dec 11 on that last week's page could not read. Finviz Elite breadth ran cleanly and agrees with the constituent compute within 0.6 pts.

---

## VOLATILITY REGIME

| Metric | Current | 1W Ago | 1M Ago | Regime |
|---|---|---|---|---|
| VIX | **14.82** | 17.39 | 28.29 | 🟢 **Four closes under 18: 17.00 / 17.35 / 15.68 / 14.82; lowest close since Sep 22** |
| VIX 20-Day MA | ~20.76 | ~23.38 | — | — |
| VIX Trend | **-14.8% WoW** | — | — | — |
| VIX3M (term structure) | 18.71 (VIX/VIX3M **0.792**) | 20.29 (0.857) | 26.29 (1.076) | 🟢 **0.855 / 0.862 / 0.818 / 0.792; steepest contango since Aug 14** |
| Implied SPY Move (30D) | ~±4.3% | ~±5.0% | — | — |
| VVIX (VIX of VIX) | **79.12** | 87.58 | 115.38 | 🟢 **87.38 / 87.35 / 81.53 / 79.12; lowest close in the trailing 252 sessions** |
| Total Put/Call Ratio (CBOE) | 0.61 (5D avg 0.74) | 0.74 (5D avg 0.91) | 0.98 | 🟡 **0.76 / 0.89 / 0.72 / 0.61; Thursday is the lowest of the eleven days fetched** |
| Equity Put/Call Ratio (CBOE) | 0.44 (5D avg 0.53) | 0.52 (5D avg 0.62) | 0.64 | 🟡 **0.57 / 0.57 / 0.53 / 0.44; a new low for the fetch again** |

> *Source note: VIX prints vary by vendor; discrepancies of ~2–3 pts are common across quote sources (delayed feeds, spot vs. VX futures, stale prints). Canonical reference: CBOE official close / FRED VIXCLS. The Thursday close was cross-checked against the **CBOE official daily history file (VIX_History.csv): Thu 2026-12-24 close 14.82, high 15.69, low 14.69**, an exact match for Yahoo ^VIX on all four sessions. **FRED VIXCLS** is posted through Wed 12/23 and agrees on Mon–Wed. The 1M column is Wed 11/25 (20 sessions back). The 5D averages are the last five sessions, so this week's includes Fri 12/18. **The 1W-ago 20-day MA is restated:** last week's page printed ~22.92; the 20 closes ending 12/18 average 23.38 on this fetch (23.35 on FRED's closes). **Put/call ratios** are from CBOE's official daily market statistics file (cdn.cboe.com daily_options), Thu 12/24 vs. Fri 12/18 and Wed 11/25. Index put/call 0.74 Thursday (5D avg 0.85, from 1.04). SPX + SPXW + SPXO 0.82 Thursday (5D avg 0.92, from 1.13). Thursday was a half session, so its ratios rest on thin volume.*

**Marky Interpretation:** Nothing on this panel is flashing. VIX closed under 18 on all four days and finished at **14.82**, the lowest since Sep 22. Five weeks ago it closed at 35.89. The curve is in its steepest contango since August (0.792) and VVIX is at a one-year low. What I'd watch is the other side: equity put/call at **0.44** means almost nobody is paying for protection, and Thursday was a half day. The trigger is green. The cushion is thin.

---

## YIELD CURVE

| Maturity | Yield | 1W Change | 1M Change | Implication |
|---|---|---|---|---|
| 13-Week (T-Bill) | **4.330%** | +0.040% | +0.175% (vs. 4.155% on 11/25) | 🟡 **52-week closing high 4.335 Wednesday: 4.303 / 4.330 / 4.335 / 4.330; Monday's 3M auction cleared 4.345% (wiki/economic-calendar.md)** |
| 2-Year | **4.85%** (FRED DGS2, Tue 12/22, see note) | **+0.04%** (vs. 4.81% Fri 12/18) | +0.24% (vs. 4.61% on 11/25) | **4.86 Monday, 4.85 Tuesday; Wed 12/23 and Thu 12/24 not yet posted on FRED** |
| 5-Year | 4.862% | +0.044% | +0.202% | Closes 4.854 / 4.853 / 4.869 / 4.862 |
| **10-Year** | **5.028%** | **+0.049%** | +0.180% | 🔴 **Over 5.00% on all four closes: 5.010 / 5.011 / 5.028 / 5.028; first weekly close over the line since Dec 4** |
| **10Y–2Y Spread** | **~+18 bps** (Thu 10Y vs. Tue 2Y, see note) | +1 bp vs. last week's +17 | — | **Mixed-day number; same-day Tuesday basis +17 (FRED 5.02 vs. 4.85)** |
| **10Y–5Y Spread** | **~+16.6 bps** | +0.5 bps (was +16.1) | — | Little changed |
| **10Y–3M Spread** | **~+70 bps** | **+1 bp** (was +69) | — | 🟢 **Positive; the whole curve moved up together** |

> *2Y source: FRED DGS2, Tue 2026-12-22 (latest posted print; the series was last updated Dec 23), so the 10Y–2Y spread in facts.json pairs Thursday's 10Y with Tuesday's 2Y. Last week's 2-year was Thu 12/17 (4.81%); Friday 12/18 has since posted, also 4.81%. FRED's constant-maturity 3M (DGS3MO) was 4.45% on Tue 12/22, up from 4.42% on 12/18. ^IRX is a discount-basis T-bill yield and reads lower than the constant-maturity 3M; this page and facts.json use ^IRX for series continuity. The 10Y trigger cell is red for the level, not the curve: the Yield Curve trigger grades inversion, and nothing is inverted.*

**Ophelia Interpretation:** The 10-year is back over 5.00% and stayed there: **5.028%**, +4.9 bps, with every maturity up 4 to 5 bps. So the curve didn't change shape, it moved up. The 10-year breakeven rose to **2.17%** (T10YIE, Thu 12/24, from 2.14%), so the real 10-year is about **2.86%**, from ~2.84%. Bills rose at every auction (wiki/economic-calendar.md), and the 3-month made another 52-week closing high. No maturity is inverted.

**Yield Curve Regime:** 🟡 **Positive and parallel-higher, with the 10-year over 5.00% (standing issue #206; regime issue #296).** Next gates: **2-, 5- and 7-year note auctions Dec 28–29; FOMC minutes Wed Dec 30** (wiki/economic-calendar.md).

---

## CREDIT SPREADS

> *All five FRED series are live this week, read through Wed 2026-12-23 (FRED's latest post). 1W ago is Fri 12/18 and 1M ago is Wed 11/25. **Backfill of the prints last week's page could not read, HY–IG in bps: 281 (12/11) / 284 / 288 (12/15) / 286 / 272 / 268 (12/18).** Last week's carried figure was 279 (12/10).*

| Spread | Current | 1W Ago | 1M Ago | Regime |
|---|---|---|---|---|
| HY OAS (ICE BofA US HY, BAMLH0A0HYM2) | **355 bps** (Wed 12/23) | 365 bps | 377 bps | 🟡 **357 / 358 / 355; -10 on the week, -36 from the 391 peak on Dec 15** |
| IG OAS (ICE BofA US Corp, BAMLC0A0CM) | **96 bps** (Wed 12/23) | 97 bps | 99 bps | 🟢 **96 / 97 / 96; peaked at 103 on Dec 15–16** |
| **HY–IG Spread** | **259 bps** (Wed 12/23) | 268 bps | 278 bps | 🟡 **Over 250 at every print in the fetch (from Nov 18); 261 / 261 / 259; -29 from the 288 peak** |
| EM Corporate OAS (BAMLEMCBPIOAS) | **193 bps** (Wed 12/23) | 197 bps | 203 bps | 🟢 **194 / 194 / 193** |
| CCC & Lower OAS (ICE BofA, BAMLH0A3HYC) | **1,332 bps** (Wed 12/23) | 1,349 bps | 1,417 bps | 🟡 **1,342 / 1,341 / 1,332; -17 bps** |
| **HYG Price** | **$76.37** | **$76.04** | $76.52 (11/25) | 🟡 **+0.43%; closes 76.16 / 76.12 / 76.20 / 76.37; 52-week closing low was $75.95 on Dec 10** |
| **LQD Price** | **$103.04** | **$103.20** | $104.29 (11/25) | 🟡 **-0.16%; higher rates** |

**Cecil Interpretation:** I have my prints back, and they tell me what I missed. HY–IG went to **288** on Dec 15, wider than the 279 I was carrying, on the day VIX closed at 25.40. It has come in 29 bps since, to **259** on Wednesday. That's still over my 250 line, where it has been at every print I have, back to Nov 18. CCC tightened another 17 bps and HYG finally rose with stocks (+0.43%), so this week credit did confirm. I said I'd change my mind under 250. It's 9 bps away.

**Credit Regime:** 🟡 **Yellow, measured this time: HY–IG 259 bps, over 250 and narrowing.** A print under 250 turns this green; the Dec 15 peak (288) is the level that would have to be retaken to turn it the other way.

---

## MARKET BREADTH

> *S&P 500 rows are computed from the daily closes of the 503 constituents (Yahoo, list from Wikipedia's S&P 500 table; 50D/200D = simple MA of closes, 503 / 500 members with full history; a new high/low means the day's high/low reached the trailing 252-session extreme). Cross-check: **Finviz Elite** (`finviz_elite breadth`, 503 members, fetched 2026-12-27 00:52 UTC) shows 443 advancers / 60 decliners (443 / 60 here), 266 members above the 50-day (**52.9%** vs. **52.3%** here), 290 above the 200-day (**57.7%** vs. **58.0%**), and 13 new highs / 0 new lows (13 / 0 here). Every gap is within 0.6 pts. Market-wide rows are Finviz's NYSE + Nasdaq + AMEX stock totals for Thursday (5,533 stocks, ETFs and funds excluded). The 1W comparison is Fri 12/18 as recomputed on this fetch with the current member list (42.0% and 50.4%; last week's page printed 41.7% and 50.0%). The 1M comparison is Wed 11/25. 5D averages are the last five sessions and include Fri 12/18.*

| Metric | Current | 5D Avg | 20D Avg | Regime |
|---|---|---|---|---|
| S&P 500 Advance/Decline (Thu) | **7.38** (443 up / 60 down) | 3.82 | 1.95 | 🟢 **Advancers 305 / 309 / 409 / 443; more up than down every day** |
| Market-wide Advance/Decline (Thu, Finviz) | 2.15 (3,623 up / 1,686 down) | — | — | 🟢 **From 1.60 a week ago** |
| S&P 500 New 52-Week Highs | **13** | 5.8 | 8.8 | 🟡 **2 / 2 / 7 / 13; better, still only 13 of 503** |
| S&P 500 New 52-Week Lows | **0** | 1.8 | 7.2 | 🟢 **5 / 0 / 1 / 0; from 33 on Dec 16** |
| Market-wide New Highs / Lows (Thu, Finviz) | 110 / 123 | — | — | 🟡 **From 123 / 178; lows still lead, narrowly** |
| **S&P 500 % Above 50D MA** | **52.3%** (1W 42.0%, 1M 59.6%) | 44.5% | 49.4% | 🟢 **42.0 / 40.2 / 46.1 / 52.3; crossed 50% on Thursday's half session** |
| **S&P 500 % Above 200D MA** | **58.0%** (1W 50.4%, 1M 55.0%) | 53.4% | 54.1% | 🟢 **51.6 / 52.4 / 54.6 / 58.0; up every day** |
| Market-wide % Above 50D / 200D (Thu, Finviz) | 38.7% / 33.7% | — | — | 🔴 **From 35.0% / 31.8%; two-thirds of all stocks are still under both** |
| Equal-Weight (RSP) vs. Cap-Weight (SPY), 1W | **-0.46 pts** (RSP +1.31% vs. SPY +1.77%) | — | 1M: **-2.31 pts** | 🟡 **Closer than last week's -1.66; equal weight still trails** |
| Sector ETFs above own 50D MA | **5 of 12** (XLI, XLY, XLC, XLU, XLRE) | — | — | 🟡 **From 3; XLF and XLV are within 0.3% under theirs** |

**Marky Interpretation:** This is the week breadth did the work, not the index. SPY added 1.77% and the share of members above the 50-day added **10 points**, to 52.3%. Advancers beat decliners on all four days, and new lows went to zero. SPY closed at $740.23, **over its 50-day ($738.61) and its 200-day ($737.04)** for the first time since at least mid-November, and 5.0% under its 52-week closing high. Two cautions. The cross of 50% happened on a half day, on Thursday only; Tuesday was 40.2%, a fifth of a point from red. And market-wide, only 38.7% of stocks are above their 50-day.

**Breadth Regime:** 🟢 **Green on Thursday's close (52.3%), up from yellow, by 2.3 pts and one half session.** A full-volume close over 50% next week confirms it.

---

## SECTOR CORRELATION MATRIX

*30-day rolling correlation of daily returns vs. SPY (30-calendar-day window, 21 sessions 2026-11-25 → 2026-12-24; the 1W-ago column is last week's published window ending 2026-12-18, which this fetch reproduces to three decimals for all twelve)*

| Sector | ETF | vs. SPY Correlation | 1W Ago | Regime |
|---|---|---|---|---|
| 🖥️ Technology | XLK | **0.926** | 0.959 | 🔥 **High beta** |
| ⚙️ Industrials | XLI | **0.883** | 0.930 | 🔥 **High beta** |
| 💻 Semiconductors | SMH | **0.825** | 0.910 | 🔥 **High beta, falling (-0.085)** |
| 🏦 Financials | XLF | **0.825** | 0.851 | 🔥 **High beta** |
| 🛍️ Consumer Discretionary | XLY | **0.796** | 0.896 | 🔥 **High beta, falling (-0.100)** |
| 📡 Communication Services | XLC | **0.688** | 0.818 | 🟡 **Moderate, falling (-0.130)** |
| ⛏️ Materials | XLB | **0.635** | 0.754 | 🟡 **Moderate, falling (-0.119)** |
| ⛽ Energy | XLE | **0.549** | 0.342 | 🟡 **Moderate, rising (+0.207)** |
| ⚡ Utilities | XLU | **0.528** | 0.616 | 🟡 **Moderate** |
| 🏠 Real Estate | XLRE | **0.447** | 0.585 | 🟡 **Low-moderate, falling (-0.138)** |
| 🏥 Healthcare | XLV | **0.418** | 0.374 | 🟡 **Low-moderate** |
| 🍞 Consumer Staples | XLP | **0.241** | 0.146 | 🟡 **Low, further from zero (+0.095)** |

**Ophelia Interpretation:** **Nine of twelve fell.** Last week the sectors fell together and rose together; this week they went their own ways. Part of it is arithmetic: the window dropped Nov 19–24, four of the most one-directional days of the autumn. Part of it is real: on Tuesday SMH lost 4.74% on the export-control bill (tech desk, issue #292) while SPY lost 0.38%.

**The key insight:** energy rose again (+0.207, after +0.202 last week) and is now mid-table at 0.549. Two weeks ago it was 0.140. Oil stocks have stopped being a diversifier while the rest of the table became more of one.

**Alert:** No strict-criterion flip (positive → negative) this week. All twelve are positive; XLP at 0.241 is the lowest.

---

## SECTOR ROTATION FLOW

*1-Day / 1-Week / 1-Month performance vs. SPY (1D = Thu 12/24 vs. Wed 12/23; 1W = Fri 12/18 to Thu 12/24, four sessions; 1M = 20 sessions from Wed 2026-11-25). SPY: +0.79% / +1.77% / +3.28%, price only.*

| Sector | ETF | 1D vs. SPY | 1W vs. SPY | 1M vs. SPY | Rotation Signal |
|---|---|---|---|---|---|
| 📡 Communication Services | XLC | +0.42% | **+1.78%** | +8.72% | 🟢 **+3.54%; over both averages; best of the month** |
| ⛽ Energy | XLE | +0.09% | **+1.62%** | -1.35% | 🟢 **+3.38%; 2.8% over its 200D, 2.1% under its 50D; issue #295** |
| ⚙️ Industrials | XLI | -0.14% | +0.45% | +0.83% | 🟢 **+2.22%; back over its 50D, 1.6% under its 200D** |
| 🏦 Financials | XLF | +0.26% | +0.40% | -4.01% | 🟢 **+2.17%; 13 cents under its 50D** |
| 🏠 Real Estate | XLRE | +0.40% | +0.20% | -0.30% | 🟢 **+1.96%; over both averages** |
| 🏥 Healthcare | XLV | +0.17% | +0.17% | -4.48% | 🟡 **+1.93%; 55 cents under its 50D** |
| ⚡ Utilities | XLU | 0.00% | -0.09% | -3.10% | 🟡 **+1.68%; over its 50D, 31 cents under its 200D; issue #294** |
| ⛏️ Materials | XLB | +0.06% | -0.19% | -6.17% | 🟡 **+1.57%; still under both averages** |
| 🛍️ Consumer Discretionary | XLY | -0.26% | -0.63% | -1.99% | 🟡 **+1.14%; over both averages; issue #293** |
| 🍞 Consumer Staples | XLP | -0.06% | -1.91% | -6.85% | 🔴 **-0.15%; 87 cents under its 50D** |
| 🖥️ Technology | XLK | -0.34% | -2.19% | +4.27% | 🔴 **-0.42%; 0.9% under its 50D; issue #292** |
| 💻 Semiconductors | SMH | -1.46% | **-6.43%** | +2.92% | 🔴 **-4.67%, the worst; 5.9% under its 50D and 15.2% under its 200D; issue #292** |

> *Returns here and in facts.json are price only, on unadjusted closes, and 50D and 200D are simple averages of unadjusted closes. **The eleven SPDR sector funds went ex-dividend on Monday Dec 21** (sector desk pages), so each fund's weekly figure here is lower than the desk pages', which measure against dividend-adjusted Dec 18 closes: XLK -0.42% here vs. -0.27% there, XLF +2.17% vs. +2.57%, XLP -0.15% vs. +0.86%. On a total-return basis staples rose on the week. SPY's ex-date was Dec 18, so its week is unaffected.*

**Ophelia Interpretation:** **Last week two sectors beat SPY. This week six did, and the two that led last week are at the bottom.** Semiconductors gave back 4.67% and technology 0.42% (export-control bill and S&P's Nvidia cut, per the tech desk, issue #292). Communication services and energy led. Nine of twelve sectors rose on price; XLP's -0.15% is a dividend, not a decline. **The XLK leadership trigger is not crossed**: -2.19 vs. SPY on the week, +4.27 over a month.

**The risk:** SPY made its gain without its largest sector. That is what broadening looks like, and it is also what a market looks like when its leadership is being sold. XLK is 0.9% under its 50-day and 3.5% under its 200-day.

---

## CROSS-ASSET SIGNALS

| Asset | Level | 1W Change | 1M Change | Implication |
|---|---|---|---|---|
| DXY (US Dollar Index) | **106.06** (Yahoo DX-Y.NYB) | -0.22% | +2.31% | 🔴 **Over 105 on all four closes: 106.16 / 106.11 / 106.37 / 106.06; 52-week closing high is 106.62 (Dec 16)** |
| EUR/USD | 1.0675 | -0.52% | -2.62% | 🟡 **Three pips over its 52-week closing low on the fetch (1.0672, Dec 17)** |
| USD/JPY | 161.81 | +0.19% | +1.60% | 🟡 **Over 160 all week** |
| GBP/USD | 1.2750 | -0.33% | -2.76% | 🟡 **New 52-week closing low on the fetch Thursday** |
| WTI Crude | **$81.25 (CLF27 settle, as_of 2026-12-18)** ⚠️ **STALE** | — | — | ⚪ **No feed number for this week; last week's settlement, under $90** |
| Gold | **$3,659.10 (GCZ26 settle, as_of 2026-12-18)** ⚠️ **STALE** | — | — | ⚪ **No feed number for this week** |
| Copper | $5.4550/lb (HG=F front month) | +1.34% | +2.30% | 🟡 **Up from the Dec 16 52-week closing low (5.2225)** |
| Bitcoin | **$49,856** (Fri 12/25 UTC close) | **+9.09%** | **-17.43%** | 🟡 **Best week of the month: 44,984 / 47,984 / 46,999 / 49,187 / 49,856; still under $50,000** |
| HY Bonds (HYG) | $76.37 | +0.43% | -0.20% | 🟢 **Rose with stocks this week** |
| IG Bonds (LQD) | $103.04 | -0.16% | -1.20% | 🟡 **Rates** |
| Long Treasuries (TLT) | $79.67 | -0.83% | -3.13% | 🔴 **Second down week; lowest close since Nov 17** |
| TIPS Breakeven (10Y) | 2.17% (FRED T10YIE, Thu 12/24) | +0.03 pts | +0.05 pts | 🟡 **Up from 2.07 on Dec 15 without a down day; real 10Y ~2.86%** |

> *DXY from Yahoo's ICE DXY series (DX-Y.NYB), carried in macro/facts.json at 106.06 (tolerance 1%). 1W changes use this run's Yahoo fetch for both endpoints (Fri 12/18 to Thu 12/24); 1M is vs. Wed 11/25. **FX daily bars:** facts.json carries the Thu 12/24 daily bars (161.81, 1.0675); Yahoo has no EUR/USD or USD/JPY bar dated Dec 25. **WTI and gold (feed contract), STALE:** `data/market_state.json` is as_of 2026-12-18 because the feed's writer refused the holiday Friday ("no SPY bar dated 2026-12-25, and none after it yet; a holiday cannot be told from a late post, so no earlier session is substituted"; the week stays owed and the next feed run writes it). Per the standing rule this page keeps last week's WTI $81.25 (CLF27, yahoo:CLF27.NYM) and gold $3,659.10 (GCZ26, yahoo:GCZ26.CMX) with their own as_of and `stale: true` in facts.json, and shows no weekly change. CL=F and GC=F were not used. For direction only, and not this page's number: the energy desk reads the February contract at $80.93 on the Dec 24 bar, +$0.24 on the week (wiki/energy.md, issue #295). **Bitcoin:** the Fri 12/25 UTC daily bar is present ($49,856, same value and as_of in facts.json), so its week is Friday to Friday; its 1M is vs. Wed 11/25 ($60,378).*

**Ophelia Interpretation:** **More agreed with stocks this week than last.** High yield rose, copper rose 1.3%, Bitcoin rose 9%. The dissent is all in rates and the dollar: TLT lost another 0.83% to its lowest close since Nov 17, the 10-year is over 5.00%, and the dollar spent a second full week over 105 with sterling at a one-year low. I can't speak to oil or gold on this page this week.

**The risk:** the same one, sharper. Stocks are 5% from their high while the bill market fully prices a January hike (wiki/economic-calendar.md). Wednesday's FOMC minutes arrive in year-end trading, after three note auctions in two days.

---

## CANARY WATCH TRIGGER BOARD

| Signal | Status | Trend | Trigger Level |
|---|---|---|---|
| VIX Regime | 🟢 **Green; four closes under 18** | 14.82 (-14.8% WoW); VVIX 79.12; VIX/VIX3M **0.792**; total put/call 0.61 | 🟡 >20 | 🔴 >25 |
| Yield Curve | 🟡 Positive; 10Y over 5.00% all week | 10Y 5.028% (+4.9 bps); 2Y 4.85% Tue (+4 bps); 10Y–2Y ~+18 mixed-day (+17 same-day Tue), 10Y–3M +70 (+1) | 🟡 <0 (inverted) | 🔴 <-50 bps |
| Credit Spreads | 🟡 **Measured again: over 250, narrowing** | HY–IG 259 bps Wed 12/23 (268 on 12/18; peak 288 on 12/15); HY 355, IG 96, CCC 1,332; HYG +0.43% | 🟡 HY–IG >250 bps | 🔴 >350 bps |
| Market Breadth | 🟢 **Green on Thursday's half-day close; yellow Mon–Wed (low 40.2% Tue)** | S&P 500 52.3% above 50D, 58.0% above 200D; new highs/lows 13 / 0; RSP -0.46 pts vs. SPY WoW; market-wide 38.7% above 50D | 🟡 <50% above 50D MA | 🔴 <40% |
| Sector Rotation | 🟢 **XLK -2.19 vs. SPY on the week; +4.27 over a month** | XLC and XLE lead; SMH, XLK, XLP lag; 6 of 12 beat SPY | 🟡 XLK -5% vs. SPY | 🔴 XLK -10% |
| Sector Correlation | 🟢 **No flip; all twelve positive, nine lower** | XLP **0.241** the lowest (from 0.146); XLE 0.549; XLK 0.926 | 🔴 positive → negative flip | — |
| DXY | 🔴 **Four closes over 105** | 106.06 (-0.22% WoW) | 🟡 >102 | 🔴 >105 |
| Geopolitics | 🟢 ⚠️ **Graded on a STALE number** | WTI $81.25 (CLF27, Fri 12/18 settle; facts.json, stale). Energy desk: Feb contract $80.93 on Dec 24 (#295) | 🟡 Oil >$90 | 🔴 Oil >$100 |
| Credit Risk | 🟡 CCC and EM tighter (CDS not sourced) | XLF +2.17% to $56.10, 13 cents under its 50-day; EM OAS 193 (-4); CCC 1,332 (-17) | 🟡 CDS widening | 🔴 Bank stress |
| Policy | 🔴 **Live hiking cycle: 4.00–4.25%; bills price January** | 3M auction 4.345%; core PCE 3.4% Y/Y; GDPNow 0.8% (wiki/economic-calendar.md, #296); minutes 12/30 | — | — |
| Overall Risk | 🟡 **HIGH CAUTION, unchanged** | — | — | — |

**Weekly Narrative — Overall Assessment:** A quiet four-day week that broadened, with rates going the wrong way underneath it. The ledger: (1) **SPY +1.77% to $740.23**, up three days of four, back over its 50-day and 200-day, 5.0% under its 52-week closing high; (2) **VIX closed under 18 every day and ended at 14.82**, the lowest since Sep 22, with equity put/call at 0.44; (3) **breadth went from 42.0% to 52.3% of members above the 50-day**, crossing 50% on Thursday's half session; new lows fell to zero; (4) **leadership rotated**: six sectors beat SPY, led by XLC (+3.54%) and XLE (+3.38%), while SMH fell 4.67% and XLK 0.42% on the export-control bill (issue #292); (5) **the 10-year closed over 5.00% all four days**, at 5.028% (+4.9 bps), and the 3-month bill made a 52-week closing high (4.335%); (6) **credit was read again**: HY–IG 259 bps, down from 268 and from a 288 peak on Dec 15 that last week's page could not see; (7) **the data split** (wiki/economic-calendar.md): confidence 92.2, durable goods -1.6% and new home sales weak, against claims at 181K and core PCE in line at 3.4% Y/Y; (8) **the dollar held over 105** (106.06) and sterling made a one-year low; (9) **Bitcoin +9.1%, copper +1.3% and HYG +0.4%** confirmed; **TLT -0.8%** did not; (10) **WTI and gold were not read**: the feed wrote no file for the holiday week.

The fragilities: (1) the breadth cross is one half-session old; (2) the 10-year is over 5.00% going into three note auctions and the FOMC minutes; (3) protection is cheap and little is owned (VIX 14.82, equity put/call 0.44); (4) technology and chips, the largest weights, are under their 50-day averages; (5) HY–IG is still over 250; (6) **this page is blind on oil and gold this week.**

**The Canary Watch verdict:** 🟡 **HIGH CAUTION**, unchanged. Composition: **Market Breadth** goes yellow → green; **Credit Spreads** goes from yellow by carry to yellow by measurement; **VIX Regime**, **Sector Rotation**, **Sector Correlation** stay green; **Geopolitics** stays green on a stale oil number; **Yield Curve**, **Credit Risk** stay yellow; **DXY**, **Policy** stay red. Five green against two red is better than last week, and the verdict still doesn't move: the one upgrade rests on a half day, and the 10-year went back over 5.00% in the same week. **Last week's condition, checked:** that page said its downgrade should be reversed if the missing prints showed HY–IG wider than 279. They did, at 288 on Dec 15, and the spread was back to 268 by Dec 18, so the downgrade stands on the later prints. Of the four strict criteria, **one is met: HY–IG above 250 bps (259), and narrowing**. VIX did not close above 20, the curve is positive at every maturity, and no correlation flipped from positive to negative. **Issue #297 was opened this run**; #281 (last week's) is still open. Related: #292, #293, #294, #295 (sector triggers), #296 (regime flags), #206 (10-year over 5%). Watch: (1) a full-session close with S&P 500 % above 50D over 50%; (2) the FOMC minutes Wednesday 2:00 PM ET; (3) the 2-, 5- and 7-year auctions Monday and Tuesday; (4) HY–IG under 250; (5) XLK against its 50-day ($169.06); (6) the feed's catch-up file for WTI and gold.

---

## COUNCIL READ — What This Means for Monday

*(Carried from 2026-12-19, not rewritten: no major regime shift this week. The verdict is unchanged at HIGH CAUTION. The quotes below are last week's and their numbers are last week's. Against their own stated conditions: the 10-year is now over 5.00% (5.028%); Marky's two conditions, SPY over its 200-day and more than 50% of members above the 50-day, were both met on Thursday's close ($740.23; 52.3%), and six sectors beat the index; Cecil's 250 line is not crossed (HY–IG 259).)*

**Ophelia:** *"I kept the duration last week and it cost me: TLT fell 1.8% and gave back the whole gain. Core PPI and import prices were hot, the consumer is firm, and January is about 85% priced. I don't add duration 2 bps under 5.00% with PCE on Wednesday. Housing is the part of the economy that is actually breaking, and that is the case for owning bonds later, not Monday."*

**Marky:** *"VIX under 20 is what I was waiting for two weeks ago, and I have it. My other condition was the S&P over 50% of members above the 50-day, and that's 41.7%. One out of two. The leaders are chips and tech, and nothing else beat the index. I respect the bounce, but I want SPY over its 200-day at $735.89 and more than two sectors leading before I call it a turn."*

**Cecil:** *"I have no high-yield or investment-grade spread after December 10, so I won't pretend to a view on them. CCC came in 27 bps, which is good. HYG went nowhere in a week stocks rose 3%, which isn't. I stay at zero in high yield until I see the prints. Under 250 I change my mind. Over 300 I get louder."*

---

## SOURCES & REFERENCES

- Yahoo Finance (yfinance, single fetch 2026-12-26 ~19:47 ET): VIX, VIX3M, VVIX, SPY, RSP, 12 sector ETFs, Treasury yield proxies (^IRX/^FVX/^TNX), DXY (DX-Y.NYB), FX (EURUSD=X, JPY=X, GBPUSD=X), copper (HG=F), Bitcoin (BTC-USD), bond ETFs (HYG, LQD, TLT, IEF). "The fetch" for highs and lows means daily bars from 2025-08-01, the trailing 252 bars for "52-week". Correlations use trading days only (21 sessions). All closes are unadjusted
- data/market_state.json (Universe & Data Feed Builder): **as_of 2026-12-18; no file was written for the holiday week.** WTI $81.25 (CLF27) and gold $3,659.10 (GCZ26) in facts.json are carried from it with `stale: true`; CL=F and GC=F were not used
- CBOE: official VIX daily history (cdn.cboe.com VIX_History.csv), Thu 2026-12-24 close 14.82, exact match on all four sessions; daily options market statistics (cdn.cboe.com daily_options) for total / equity / index / SPX put/call ratios, 12/14–12/24 and 11/24–11/25
- FRED (St. Louis Fed): the runner's own connection was closed by the server on all nine series (two attempts each). All nine were then read in the browser from the same fredgraph CSV endpoint: DGS2, DGS10 and DGS3MO (through Tue 12/22), BAMLH0A0HYM2, BAMLC0A0CM, BAMLEMCBPIOAS, BAMLH0A3HYC and VIXCLS (through Wed 12/23), T10YIE (through Thu 12/24). No series is stale this week
- Federal Reserve: fed funds range (4.00–4.25%) and stance unchanged in facts.json since the Dec 9 decision. `next_macro_gate` rolled forward to the Dec 28–Jan 1 week from wiki/economic-calendar.md (updated 2026-12-26)
- Breadth: S&P 500 constituent closes via Yahoo (503 members; constituent list from Wikipedia's S&P 500 table), cross-checked against Finviz Elite (`finviz_elite breadth`, S&P 500 and market universes, fetched 2026-12-27 00:52 UTC). Only derived counts and percentages are published
- Internal desk cross-references, used for every news item on this page; none was re-sourced by this run: wiki/economic-calendar.md (data prints, auctions, GDPNow, next week's schedule), wiki/energy.md, and the desks' trigger issues #292 (tech), #293 (discretionary), #294 (utilities), #295 (energy), #296 (regime flags)
- GitHub issues cross-referenced this run: #206, #281, #292–#296. **Issue #297 was opened this run** for the one strict criterion met (HY–IG above 250 bps) and the credit backfill

---

*Last updated by Saturday Research Crew: 2026-12-26 (single-agent run, Saturday evening; holiday week, market data as of Thu 2026-12-24 closes, markets closed Fri 2026-12-25; macro/facts.json regenerated from the same fetch; breadth live from S&P 500 constituents with a Finviz Elite cross-check; put/call live from CBOE; HY, IG and EM OAS live from FRED through Wed 2026-12-23; WTI and gold STALE as of 2026-12-18 because the feed wrote no file for the holiday week)*
*Next update: Every Saturday 7:39 PM ET*
*Data sources: Yahoo Finance (yfinance), data/market_state.json (feed), CBOE, FRED, Finviz Elite, Federal Reserve (via wiki/economic-calendar.md)*
