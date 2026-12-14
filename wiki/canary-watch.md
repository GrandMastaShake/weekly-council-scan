# Wiki — Canary Watch

> **The Early Warning System for the Market Consciousness Orchestra**
>
> *"The canary does not predict the mine collapse. It simply dies first. Watch the canary."* — Marky

> **Truth layer:** every macro number on this page equals `macro/facts.json` (generated 2026-12-13, same fetch, commit bdaf28c, pushed 22:20 ET Sunday). Week ending Friday 2026-12-11 closes, five full sessions. `truth_check --facts` before push: **28 ok / 0 warn / 0 fail / 0 skip**.

> **Run note: LATE.** This run was scheduled for Saturday 2026-12-12 19:39 ET and ran Sunday 2026-12-13 from 21:39 ET, after the session was interrupted. **Synthesis's 8:26 PM Saturday slot ran without this week's facts.json**; anything it wrote Saturday rests on the 2026-12-05 table. **WTI and gold are from the 2026-12-11 feed** (`data/market_state.json`, which landed Sunday 22:05 ET), not stale. **FRED timed out from the runner's own connection again** (eleventh week); all nine series were fetched through a second network path, posted through **Thu 12/10** (T10YIE through Fri 12/11). **Friday is not in the credit or 2-year rows.** **No row on this page is stale.** Finviz Elite breadth ran cleanly (through the finviz MCP connector this week, not the command line) and agrees with the constituent compute within 0.2 pts on both moving-average gauges.

---

## VOLATILITY REGIME

| Metric | Current | 1W Ago | 1M Ago | Regime |
|---|---|---|---|---|
| VIX | **23.25** | 21.67 | 18.70 | 🟡 **Over 20 on all five closes: 23.26 / 21.83 / 20.73 / 26.23 / 23.25; Thursday closed over 25** |
| VIX 20-Day MA | ~24.21 | ~23.19 | — | — |
| VIX Trend | **+7.3% WoW** | — | — | — |
| VIX3M (term structure) | 24.22 (VIX/VIX3M **0.960**) | 22.54 (0.961) | 20.06 (0.932) | 🟡 **0.977 / 0.957 / 0.939 / 1.015 / 0.960; backwardation for one close Thursday** |
| Implied SPY Move (30D) | ~±6.7% | ~±6.3% | — | — |
| VVIX (VIX of VIX) | **106.25** | 101.44 | 96.71 | 🟡 **105.57 / 100.78 / 99.33 / 115.52 / 106.25** |
| Total Put/Call Ratio (CBOE) | 0.91 (5D avg 0.91) | 0.91 (5D avg 0.86) | 0.89 | 🟢 **0.92 / 0.92 / 0.99 / 0.83 / 0.91; no close over 1.00, and the lowest reading came on the selloff day** |
| Equity Put/Call Ratio (CBOE) | 0.58 (5D avg 0.61) | 0.64 (5D avg 0.56) | 0.72 | 🟢 **0.60 / 0.61 / 0.62 / 0.63 / 0.58; no equity hedging rush** |

> *Source note: VIX prints vary by vendor — discrepancies of ~2–3 pts are common across quote sources (delayed feeds, spot vs. VX futures, stale prints). Canonical reference: CBOE official close / FRED VIXCLS. This week the Friday close was cross-checked against the **CBOE official daily history file (VIX_History.csv): Fri 2026-12-11 close 23.25, high 27.95, low 22.68**, an exact match for Yahoo ^VIX on every session. **FRED VIXCLS** is posted through Thu 12/10 and agrees on Mon–Thu (23.26 / 21.83 / 20.73 / 26.23). 1M column is Thu 11/12 (20 sessions back). **Put/call ratios** are from CBOE's official daily market statistics file (cdn.cboe.com daily_options), Fri 2026-12-11 vs. Fri 2026-12-04 and Thu 2026-11-12; both weeks are five sessions. Index put/call 1.11 Friday (5D avg 1.06, from 1.03). SPX + SPXW + SPXO 1.25 Friday (avg 1.13, from 1.11).*

**Marky Interpretation:** Last week was the weakest yellow since this started. This week VIX closed over 20 every day, and on Thursday, an in-line CPI day, it jumped 26.5% to **26.23**, over the 25 red line, with the term structure in backwardation (1.015) for one close. Friday it gave back to **23.25** and the curve went back to contango (0.960). Put/call never crossed 1.00, so the options market was not paying up for crash protection. That makes this a volatility spike, not a panic. The trigger stays yellow on Friday's close; Thursday is the warning.

---

## YIELD CURVE

| Maturity | Yield | 1W Change | 1M Change | Implication |
|---|---|---|---|---|
| 13-Week (T-Bill) | **4.245%** | +0.027% | +0.117% (vs. 4.128% on 11/12) | 🟡 **0.2 bp under the 52-week closing high (4.247 Tuesday); closes 4.232 / 4.247 / 4.243 / 4.240 / 4.245. The Fed hiked to 4.00–4.25% Dec 9 (wiki/economic-calendar.md)** |
| 2-Year | **4.78%** (FRED DGS2, Thu 12/10 — see note) | **-0.08%** (vs. 4.86% Thu 12/3) | — | **4.79 / 4.79 / 4.83 / 4.78 / 4.78 (Fri 12/4–Thu 12/10); Friday 12/11 not yet posted** |
| 5-Year | 4.734% | -0.125% | -0.211% | Closes 4.837 / 4.848 / 4.778 / 4.775 / 4.734 |
| **10-Year** | **4.883%** | **-0.139%** | -0.220% | 🟢 **Back under 5.00%: 5.004 / 5.004 / 4.937 / 4.929 / 4.883; it fell after the hike** |
| **10Y–2Y Spread** | **~+10 bps** (Fri 10Y vs. Thu 2Y — see note) | -6 bps vs. last week's +16 | — | **Mixed-day number; same-day Thursday basis +15 (+22 a week earlier)** |
| **10Y–5Y Spread** | **~+14.9 bps** | -1.4 bps (was +16.3) | — | Flatter |
| **10Y–3M Spread** | **~+64 bps** | **-16 bps** (was +80) | — | 🟡 **Flattening from the long end** |

> *2Y source: FRED DGS2, Thu 2026-12-10 (latest posted print; Friday not yet posted), so the 10Y–2Y spread in facts.json pairs Friday's 10Y with Thursday's 2Y. Same-day Thursday (FRED DGS10 4.93% vs. DGS2 4.78%) the spread is +15. Last week's mixed-day +16 paired Friday's 10Y with Thursday 12/3's 2Y; Fri 12/4 has since posted at DGS2 4.79% / DGS10 5.01%, +22 same-day. The feed's Treasury 2-year for Fri 12/11 is 4.74 (data/market_state.json); facts.json keeps fred:DGS2 per macro/README.md. ^IRX is a discount-basis T-bill yield; FRED's constant-maturity 3M (DGS3MO) was 4.36% Thursday, about 12 bps higher. This page and facts.json use ^IRX for series continuity.*

**Ophelia Interpretation:** The Fed hiked 25 bps to **4.00–4.25%** on Wednesday and raised its 2027 median dot to 4.6% (wiki/economic-calendar.md). The long end fell anyway: the 10-year dropped **13.9 bps to 4.883%**, back under 5.00%, and the 5-year 12.5 bps. The bill stayed pinned at its high (**4.245%**). That is the bond market reading the hike as a growth risk, not an inflation fight: GDPNow fell to 1.5% and existing home sales missed badly on the same days. The 10Y breakeven slipped to **2.09%** (T10YIE, Fri 12/11), so the real 10-year is about **2.79%**, from ~2.91%. The curve flattened from the long end: **10Y–3M +64**, from +80. No maturity is inverted.

**Yield Curve Regime:** 🟡 **Positive but flattening; the 10-year back under 5.00%.** Next gates: **November PPI Dec 15; retail sales and industrial production Dec 16; housing starts and claims Dec 17** (wiki/economic-calendar.md).

---

## CREDIT SPREADS

> *OAS rows are FRED's **Thu 2026-12-10** prints, with Thu 12/3 as the week-ago column and Thu 11/12 as the month-ago column. **Friday Dec 11 is not in these rows.** Last week's open question is answered: Friday Dec 4 (payrolls day) posted at **HY 355, IG 94, HY–IG 261**, wider than Thursday. HYG and LQD are live Friday closes.*

| Spread | Current | 1W Ago | 1M Ago | Regime |
|---|---|---|---|---|
| HY OAS (ICE BofA US HY, BAMLH0A0HYM2) | **376 bps** (Thu 12/10) | 348 bps | 320 bps | 🟡 **355 / 363 / 360 / 365 / 376 since Fri 12/4; +28 bps** |
| IG OAS (ICE BofA US Corp, BAMLC0A0CM) | 97 bps (Thu 12/10) | 93 bps | 89 bps | 🟢 **94 / 96 / 95 / 95 / 97** |
| **HY–IG Spread** | **279 bps** (Thu 12/10) | 255 bps | 231 bps | 🟡 **OVER 250, eighteen prints running (from 11/17), and Thursday's 279 is the widest of the run: 261 / 267 / 265 / 270 / 279** |
| EM Corporate OAS (BAMLEMCBPIOAS) | 194 bps (Thu 12/10) | 186 bps | 167 bps | 🟡 **190 / 191 / 190 / 191 / 194; six bps under 200** |
| CCC & Lower OAS (ICE BofA, BAMLH0A3HYC) | **1,381 bps** (Thu 12/10) | 1,350 bps | 1,314 bps | 🟡 **1,358 / 1,364 / 1,359 / 1,369 / 1,381** |
| **HYG Price** | **$76.12** | **$76.35** | $76.98 (11/12) | 🟡 **-0.30%; $75.95 Thursday, a 52-week closing low** |
| **LQD Price** | **$103.79** | **$103.24** | $103.05 (11/12) | 🟢 **+0.53%; the rate rally carried it** |

**Cecil Interpretation:** Last week I said I do not call it clear until HY–IG prints under 250. Instead it reversed: **HY OAS widened 28 bps to 376**, CCC 31 bps to 1,381, and **HY–IG reached 279**, one basis point past the widest print of this run (278, Nov 25–26). It widened on four of the five prints after payrolls, most of it before Thursday's CPI-day rout, so credit moved first. HYG made a 52-week closing low Thursday even though Treasuries rallied 14 bps. LQD rose on duration. This is the split I worry about: investment grade calm, high yield pricing growth risk.

**Credit Regime:** 🟡 **Over the line, widening.** HY–IG 279 on Dec 10; HY OAS 376; CCC 1,381. The red line (HY–IG >350) is 71 bps away. Friday's print posts Monday.

---

## MARKET BREADTH

> *S&P 500 rows are computed from the daily closes of the 503 constituents (Yahoo, list from Wikipedia's S&P 500 table; 50D/200D = simple MA of closes, 503 / 500 members with full history; a new high/low means the day's high/low reached the trailing 252-session extreme). They are cross-checked against **Finviz Elite** (finviz MCP `finviz_breadth`, S&P 500 universe, 503 members, fetched 2026-12-14 03:17 UTC), which shows 242 advancers / 259 decliners (242 / 259 here), 204 members above the 50-day (**40.56%** vs. **40.4%** here), 244 above the 200-day (**48.51%** vs. **48.8%**), and 3 new highs / 17 new lows (3 / 17 here); every gap is within 0.3 pts. Market-wide rows are Finviz's NYSE + Nasdaq + AMEX stock totals for Friday (5,542 stocks, ETFs and funds excluded). The 1W comparison is last Friday recomputed on today's member list (64.1%; published 64.0%); the 1M comparison is Thu 11/12, 20 sessions back.*

| Metric | Current | 5D Avg | 20D Avg | Regime |
|---|---|---|---|---|
| S&P 500 Advance/Decline (Fri) | **0.93** (242 up / 259 down) | 0.62 | 1.35 | 🔴 **Advancers 134 / 223 / 242 / 29 / 242; more down than up every day; only 29 up Thursday** |
| Market-wide Advance/Decline (Fri, Finviz) | 0.95 (2,585 up / 2,714 down) | — | — | 🟡 **From 0.75 a week ago** |
| S&P 500 New 52-Week Highs | **3** | 9.6 | 10.2 | 🟡 **23 / 11 / 11 / 0 / 3** |
| S&P 500 New 52-Week Lows | **17** | 9.0 | 6.8 | 🔴 **5 / 6 / 6 / 11 / 17; lows over highs from Thursday** |
| Market-wide New Highs / Lows (Fri, Finviz) | 70 / 480 | — | — | 🔴 **From 204 / 188; lows lead almost seven to one** |
| **S&P 500 % Above 50D MA** | **40.4%** (1W 64.1%, 1M 69.7%) | 51.7% | 57.4% | 🟡 **61.0 / 58.4 / 57.2 / 41.6 / 40.4; -23.7 pts on the week, 0.4 pts over the red line** |
| **S&P 500 % Above 200D MA** | **48.8%** (1W 60.2%, 1M 61.4%) | 54.3% | 55.9% | 🟡 **Under 50%; -11.4 pts on the week** |
| Market-wide % Above 50D / 200D (Fri, Finviz) | 30.8% / 31.0% | — | — | 🔴 **From 39.8% / 36.5%** |
| Equal-Weight (RSP) vs. Cap-Weight (SPY), 1W | **-0.45 pts** (RSP -3.58% vs. SPY -3.13%) | — | 1M: **+2.86 pts** | 🟡 **Equal weight lagged; the selloff was broad** |
| Sector ETFs above own 50D MA | **3 of 12** (XLP, XLRE, XLC) | — | — | 🔴 **From 9** |

**Marky Interpretation:** Last week the stocks inside the index were holding up while the index went nowhere. This week they broke. **The share of members above the 50-day fell from 64.1% to 40.4%**, most of it on Thursday, when only 29 of 503 stocks rose. Above the 200-day is under half. New lows beat new highs 17 to 3. SPY is **4.1% under its 200-day ($735.34)**, 5.8% under its 50-day ($748.92) and 9.5% under its 52-week closing high. Market-wide, under a third of stocks are above either average.

**Breadth Regime:** 🟡 **Yellow, from green, and 0.4 pts from red.** S&P 500 % above 50D (40.4%) is under the 50% line; red is under 40%. Market-wide gauges are deep red.

---

## SECTOR CORRELATION MATRIX

*30-day rolling correlation of daily returns vs. SPY (30-calendar-day window, 21 sessions 2026-11-12 → 2026-12-11; the 1W-ago column is last week's published window ending 2026-12-04, which this fetch reproduces to three decimals for all twelve)*

| Sector | ETF | vs. SPY Correlation | 1W Ago | Regime |
|---|---|---|---|---|
| 🖥️ Technology | XLK | **0.951** | 0.964 | 🔥 **High beta** |
| ⚙️ Industrials | XLI | **0.933** | 0.963 | 🔥 **High beta** |
| 💻 Semiconductors | SMH | **0.905** | 0.934 | 🔥 **High beta** |
| 🛍️ Consumer Discretionary | XLY | **0.895** | 0.924 | 🔥 **High beta** |
| 📡 Communication Services | XLC | **0.810** | 0.805 | 🔥 **High beta** |
| 🏦 Financials | XLF | **0.762** | 0.809 | 🔥 **High beta** |
| ⛏️ Materials | XLB | **0.762** | 0.814 | 🔥 **High beta** |
| 🏠 Real Estate | XLRE | **0.535** | 0.594 | 🟡 **Moderate** |
| ⚡ Utilities | XLU | **0.518** | 0.680 | 🟡 **Moderate, falling (-0.162)** |
| 🏥 Healthcare | XLV | **0.300** | 0.426 | 🟡 **Low-moderate, falling (-0.126)** |
| ⛽ Energy | XLE | **0.140** | 0.397 | 🟡 **Low (-0.257)** |
| 🍞 Consumer Staples | XLP | **0.022** | 0.074 | 🟡 **Near zero** |

**Ophelia Interpretation:** **Eleven of twelve fell**, and only XLC rose. That is not decoupling into strength: nearly everything fell together this week, but in different sizes on different days. Energy dropped to **0.140** because oil fell 7% on its own story (reported Iran de-escalation, issue #267). Utilities and healthcare fell because they sold off with rates on some days and against the index on others. **Staples are at 0.022**: one more week like this and they flip.

**The key insight:** the cyclical core (XLK, XLI, SMH, XLY) is still one trade at 0.90–0.95. The defensives' correlations are falling because they lost money in their own way, not because they protected anyone: XLU fell 5.85% and XLP 3.61% in a week SPY fell 3.13%.

**Alert:** No strict-criterion flip (positive → negative) this week. All twelve are positive; **XLP at 0.022 is the one to watch**.

---

## SECTOR ROTATION FLOW

*1-Day / 1-Week / 1-Month performance vs. SPY (1D = Fri 12/11 vs. Thu 12/10; 1W = Fri-to-Fri; 1M = 20 sessions from Thu 2026-11-12). SPY: +0.25% / -3.13% / -6.85%.*

| Sector | ETF | 1D vs. SPY | 1W vs. SPY | 1M vs. SPY | Rotation Signal |
|---|---|---|---|---|---|
| 📡 Communication Services | XLC | +1.07% | **+5.86%** | +10.03% | 🟢 **+2.73%, the only sector up; over its 50D, 54 cents under its 200D** |
| 🏠 Real Estate | XLRE | +0.21% | +1.35% | +5.06% | 🟢 **-1.78%; over its 50D, a cent under its 200D** |
| 💻 Semiconductors | SMH | +3.02% | +0.01% | -8.04% | 🟡 **-3.12%; 16% under its 50D** |
| 🖥️ Technology | XLK | +0.96% | +0.18% | -3.34% | 🟡 **-2.95%; 11% under its 50D** |
| 🏥 Healthcare | XLV | -0.35% | -0.06% | +2.39% | 🟡 **-3.19%; just under its 50D ($180.42); issue #264** |
| 🍞 Consumer Staples | XLP | -0.96% | -0.48% | +4.89% | 🟡 **-3.61%; over its 50D by 36 cents** |
| 🏦 Financials | XLF | -0.91% | -0.66% | +0.15% | 🟡 **-3.79%; on its 200D ($54.29) by 2 cents** |
| 🛍️ Consumer Discretionary | XLY | +0.54% | -0.77% | +2.54% | 🔴 **-3.90%; under both averages** |
| ⚙️ Industrials | XLI | +0.40% | -1.04% | +3.36% | 🔴 **-4.17%; under both averages** |
| ⛏️ Materials | XLB | -0.03% | -2.06% | +2.11% | 🔴 **-5.19%; under both averages; issue #265** |
| ⚡ Utilities | XLU | -2.75% | -2.72% | +2.28% | 🔴 **-5.85%; under both averages; issue #266** |
| ⛽ Energy | XLE | -5.06% | **-3.37%** | -1.72% | 🔴 **-6.50%, the worst; under both averages; issue #267** |

**Ophelia Interpretation:** **Eleven of twelve sectors fell, and the worst were the ones that led last week.** Energy (-6.50%), utilities (-5.85%), materials (-5.19%) and industrials (-4.17%) took the biggest losses; the sector desks opened trigger issues on four of them (#264–#267). Communication services rose 2.73% and was the only gain. Technology and semiconductors roughly matched SPY, and bounced on Friday (+0.96 and +3.02 vs. SPY) as oil fell. **The XLK leadership trigger is not crossed**: +0.18 vs. SPY on the week, -3.34 over a month.

**The risk:** there was nowhere to hide inside equities. The defensive sectors fell as much as the index, and only one sector (XLP) is over both its 50-day and its 200-day.

---

## CROSS-ASSET SIGNALS

| Asset | Level | 1W Change | 1M Change | Implication |
|---|---|---|---|---|
| DXY (US Dollar Index) | **105.51** (Yahoo DX-Y.NYB) | +0.58% | +2.27% | 🔴 **New 52-week closing high 105.67 Thursday; over 105 on two closes: 104.64 / 104.74 / 104.65 / 105.67 / 105.51** |
| EUR/USD | 1.0762 | -0.47% | -3.00% | 🟡 **52-week closing low on the fetch** |
| USD/JPY | 161.56 | +0.39% | +1.14% | 🟡 **Over 160 all week** |
| GBP/USD | 1.2908 | -0.45% | -2.78% | 🟡 **52-week closing low on the fetch** |
| WTI Crude | **$77.20 (CLF27 settle, as_of 2026-12-11)** | **-7.2%** (feed, same contract) | **-12.8%** (feed, 4W) | 🟢 **Under $80; reported Iran de-escalation (#267)** |
| Gold | **$3,720.60 (GCZ26 settle, as_of 2026-12-11)** | **-1.0%** (feed) | **-4.1%** (feed, 4W) | 🟡 **Ended two up weeks** |
| Copper | $5.3890/lb (HG=F front month) | -3.39% | -12.83% | 🟡 **0.11 over its 52-week closing low (5.2835)** |
| Bitcoin | **$46,930** (Fri 12/11 UTC close) | **+3.47%** | **-34.22%** | 🟡 **Stopped falling: low close $43,018 Sat 12/5; 47,403 / 47,298 / 50,420 / 46,877 / 46,930** |
| HY Bonds (HYG) | $76.12 | -0.30% | -1.12% | 🟡 **52-week closing low Thursday** |
| IG Bonds (LQD) | $103.79 | +0.53% | +0.72% | 🟢 **Rate rally** |
| Long Treasuries (TLT) | $81.78 | +1.58% | +2.58% | 🟢 **Duration worked** |
| TIPS Breakeven (10Y) | 2.09% (FRED T10YIE, Fri 12/11) | -0.02 pts | — | 🟡 **Lowest print since at least Nov 1 (this fetch); real 10Y ~2.79%** |

> *DXY from Yahoo's ICE DXY series (DX-Y.NYB), carried in macro/facts.json at 105.51 (tolerance 1%). 1W changes use this run's Yahoo fetch for both endpoints; 1M is vs. Thu 11/12. **FX daily bars:** per macro/README.md, Yahoo's daily bar for a pair closes near its open until the provider replaces it; facts.json carries the Fri 12/11 daily bars (161.56, 1.0762). **WTI and gold (feed contract):** facts.json carries WTI $77.20 (CLF27, yahoo:CLF27.NYM) and gold $3,720.60 (GCZ26, yahoo:GCZ26.CMX), as_of 2026-12-11, from `data/market_state.json`; both passed `truth_check --facts` against the contracts' own bars. The continuous symbols CL=F and GC=F were not used. Weekly and 4-week changes are the feed's own (d1w / d4w). **Bitcoin:** the Fri 12/11 UTC daily bar is present ($46,930, same value and as_of in facts.json). No cause for the Bitcoin move was sourced by this run.*

**Ophelia Interpretation:** **The dollar is the one asset that kept going.** DXY made another 52-week closing high (**105.67** Thursday) and closed over 105 twice, with the euro and sterling at one-year lows. Everything priced for growth fell: copper -3.39% to near its low, WTI -7.2% to **$77.20**, high yield to a 52-week low. Treasuries rallied: TLT +1.58%. Breakevens slipped to 2.09%. Bitcoin, last week's alarm, steadied at $46,930. Taken together this is a growth scare with a strong dollar. Gold fell 1.0%.

**The risk:** a hiking Fed, a one-year high in the dollar and falling commodity prices is how a slowdown gets exported. The DXY trigger is red for the first time.

---

## CANARY WATCH TRIGGER BOARD

| Signal | Status | Trend | Trigger Level |
|---|---|---|---|
| VIX Regime | 🟡 **Over 20 all week; one close over 25 (Thu 26.23)** | 23.25 (+7.3% WoW); VVIX 106.25; VIX/VIX3M **0.960** (1.015 Thursday); total put/call 0.91 | 🟡 >20 | 🔴 >25 |
| Yield Curve | 🟡 Positive, flattening | 10Y 4.883% (-13.9 bps; under 5.00%); 2Y 4.78% Thu (-8 bps); 10Y–2Y ~+10 mixed-day (+15 same-day Thu), 10Y–3M +64 (-16) | 🟡 <0 (inverted) | 🔴 <-50 bps |
| Credit Spreads | 🟡 **Over the line, widening** | HY–IG **279 bps** Thu 12/10 (eighteenth print over 250; widest of the run); HY OAS 376 (+28); CCC 1,381; EM 194 | 🟡 HY–IG >250 bps | 🔴 >350 bps |
| Market Breadth | 🟡 **Yellow, from green; 0.4 pts from red** | S&P 500 40.4% above 50D, 48.8% above 200D; new highs/lows 3 / 17; RSP -0.45 pts vs. SPY WoW; market-wide 30.8% above 50D | 🟡 <50% above 50D MA | 🔴 <40% |
| Sector Rotation | 🟢 **XLK +0.18 vs. SPY on the week; -3.34 over a month** | XLC leads; XLE, XLU, XLB lag; 11 of 12 sectors down | 🟡 XLK -5% vs. SPY | 🔴 XLK -10% |
| Sector Correlation | 🟡 **No flip; all twelve positive, eleven lower** | XLP **0.022** the lowest; XLE 0.140 (from 0.397); XLK 0.951 | 🔴 positive → negative flip | — |
| DXY | 🔴 **Two closes over 105; 52-week closing high 105.67 Thursday** | 105.51 (+0.58% WoW) | 🟡 >102 | 🔴 >105 |
| Geopolitics | 🟢 **Oil well under the line** | WTI $77.20 (CLF27, Fri settle; facts.json), -7.2% | 🟡 Oil >$90 | 🔴 Oil >$100 |
| Credit Risk | 🟡 Spreads widening, CCC wider (CDS not sourced) | XLF -3.79% to $54.31, on its 200-day; EM OAS 194, +8 bps W/W | 🟡 CDS widening | 🔴 Bank stress |
| Policy | 🔴 **Live hiking cycle: +25bp Dec 9 to 4.00–4.25%; 2027 dot 4.6%** | GDPNow 1.5%; CPI in line (core +0.2%); PPI 12/15, retail 12/16 | — | — |
| Overall Risk | 🟠 **ELEVATED: breadth and credit broke, the dollar went red** | — | — | — |

**Weekly Narrative — Overall Assessment:** A Fed week that went wrong for stocks. The ledger: (1) **SPY -3.13% to $705.29**, with a -2.93% day Thursday on an in-line CPI; 4.1% under its 200-day and 9.5% under its 52-week closing high; (2) **VIX closed over 20 all week**, over 25 on Thursday (26.23) with VIX/VIX3M at 1.015, then 23.25 Friday; (3) **breadth broke**: S&P members above the 50-day fell from 64.1% to 40.4%, only 29 stocks rose Thursday, new lows beat new highs; (4) **credit widened before stocks fell**: HY OAS 376 (+28), HY–IG 279, the widest of an eighteen-print run over 250; HYG at a 52-week closing low; (5) **the Fed hiked 25 bps to 4.00–4.25% and lifted the 2027 dot to 4.6%** (wiki/economic-calendar.md); (6) **the 10-year fell 13.9 bps to 4.883%** after the hike, the curve flattened from the long end (10Y–3M +64), and the real 10-year eased to ~2.79%; (7) **GDPNow fell to 1.5% and existing home sales missed** (wiki/economic-calendar.md); (8) **eleven of twelve sectors fell**, energy, utilities and materials the worst, XLC the only gain; four sector trigger issues (#264–#267); (9) **the dollar made another 52-week closing high (105.67)** while **WTI fell 7.2% to $77.20**, copper 3.4% and gold 1.0%; (10) **Bitcoin steadied** at $46,930 (+3.5%).

The fragilities: (1) the Fed is signalling more hikes into a growth scare; (2) high yield is widening and leading, with HY–IG at its widest of the run; (3) S&P breadth is 0.4 pts from the red line and market-wide breadth is under a third; (4) the dollar is over 105 and the euro at a one-year low; (5) defensives did not defend, so there was no rotation to hold the index; (6) XLP's correlation with SPY is near zero and could flip.

**The Canary Watch verdict:** 🟠 **ELEVATED**, up from HIGH CAUTION. Composition: **Market Breadth** goes green → yellow; **DXY** goes yellow → red; **VIX Regime**, **Yield Curve**, **Credit Spreads**, **Sector Correlation**, **Credit Risk** stay yellow; **Sector Rotation**, **Geopolitics** stay green; **Policy** stays red. Of the four strict criteria, **two were met again**: VIX closed above 20 on all five sessions (23.25 Friday, 26.23 Thursday), and HY–IG stayed above 250 bps (279, widening). The curve is positive at every maturity, and no correlation flipped from positive to negative. **A new issue was opened this run**; #253 (last week's) is still open. Related: #264, #265, #266, #267 (sector triggers). Watch: (1) S&P 500 % above 50D under 40% (red); (2) HY–IG past 300; (3) VIX closes over 25; (4) PPI Dec 15 and retail sales Dec 16 against the hawkish dots; (5) XLP's correlation going negative; (6) DXY holding over 105.

---

## COUNCIL READ — What This Means for Monday

*(Rewritten 2026-12-13: major regime shift. The verdict moved from HIGH CAUTION to ELEVATED, breadth went from green to yellow, and DXY went red for the first time.)*

**Ophelia:** *"I said the bond rally was over when the 10-year went back over 5%. The Fed proved me wrong by hiking: the 10-year fell 14 bps on the growth news that came with it. Duration did its job this week (TLT +1.6%) while stocks fell 3%, so I keep it. What I don't like is the dollar over 105 with copper near its low. That is a slowdown, not an inflation scare. PPI and retail sales next week tell me which way the Fed leans in January."*

**Marky:** *"Last week I was waiting for a VIX close under 20 to add. Instead I got a close over 25 and breadth falling 24 points in a week. SPY is 4% under its 200-day. No adds. My next condition is the S&P back over 50% of members above the 50-day. Until then this is a correction that is getting broader, not narrower."*

**Cecil:** *"I wanted HY–IG under 250 to believe the rally. It went to 279, the widest of the run, and it was already widening before Thursday's selloff. HYG made a one-year low on a week Treasuries rallied. I stay at zero in high yield and keep the IG duration. 300 is my next line."*

---

## SOURCES & REFERENCES

- Yahoo Finance (yfinance, single fetch 2026-12-13 ~21:45 ET): VIX, VIX3M, VVIX, SPY, RSP, 12 sector ETFs, Treasury yield proxies (^IRX/^FVX/^TNX), DXY (DX-Y.NYB), FX (EURUSD=X, JPY=X, GBPUSD=X), copper (HG=F), Bitcoin (BTC-USD), bond ETFs (HYG, LQD, TLT, IEF). "The fetch" for highs and lows means daily bars from 2025-08-01, the trailing 252 bars for "52-week". Correlations use trading days only (21 sessions)
- data/market_state.json (Universe & Data Feed Builder, late run 2026-12-13 21:39–22:05 ET; re-derived 22:07 ET after the US2Y backfill): as_of 2026-12-11. WTI $77.20 (CLF27) and gold $3,720.60 (GCZ26) in facts.json are taken from it, with their d1w / d4w changes; CL=F and GC=F were not used
- CBOE: official VIX daily history (cdn.cboe.com VIX_History.csv), Fri 2026-12-11 close 23.25, exact match on every session; daily options market statistics (cdn.cboe.com daily_options) for total / equity / index / SPX put/call ratios, 11/06–12/11
- FRED (St. Louis Fed): the runner's own connection timed out (Python urllib, 25-second limit, two attempts per series). All nine series were fetched through a second network path during the run (single-series fredgraph CSVs; the multi-series form returned a ZIP and was not used). Live on this page: DGS2 (4.78%, Thu 12/10; source of the 2Y row and facts.json ust_2y), DGS10 / DGS3MO (cross-checks, through Thu 12/10), BAMLH0A0HYM2 / BAMLC0A0CM / BAMLEMCBPIOAS / BAMLH0A3HYC through Thu 12/10 (and Thu 11/12 for the month-ago column), T10YIE through Fri 12/11, VIXCLS through Thu 12/10
- Federal Reserve: fed funds range (4.00–4.25%) and stance in facts.json updated for the Dec 9 decision as recorded in wiki/economic-calendar.md (updated 2026-12-13); the federalreserve.gov statement was not fetched by this run. `next_macro_gate` rolled forward to the Dec 14–18 data week from the same page
- Breadth: S&P 500 constituent closes via Yahoo (503 members; constituent list from Wikipedia's S&P 500 table), cross-checked against Finviz Elite (finviz MCP connector `finviz_breadth`, S&P 500 and market universes, fetched 2026-12-14 03:17 UTC); market-wide NYSE + Nasdaq + AMEX counts from the same run. Only derived counts and percentages are published
- Internal desk cross-references, used for every news item on this page; none was re-sourced by this run: wiki/economic-calendar.md (FOMC, dots, CPI, GDPNow, housing, next week's schedule), the sector desks' trigger issues #264 (healthcare), #265 (materials), #266 (utilities), #267 (energy, Iran report)
- GitHub issues cross-referenced this run: #253, #264, #265, #266, #267. **A new Canary issue was opened this run** for the two strict criteria met (VIX above 20; HY–IG above 250 bps)

---

*Last updated by Saturday Research Crew: 2026-12-13 (single-agent late run, Sunday evening; all market data as of Fri 2026-12-11 closes; macro/facts.json regenerated from the same fetch; breadth live from S&P 500 constituents with a Finviz Elite cross-check; put/call live from CBOE; FRED series live via a second network path after the runner's connection timed out; WTI and gold from the 2026-12-11 feed)*
*Next update: Every Saturday 7:39 PM ET*
*Data sources: Yahoo Finance (yfinance), data/market_state.json (feed), CBOE, FRED, Finviz Elite, Federal Reserve (via wiki/economic-calendar.md)*
