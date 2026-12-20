# Wiki — Canary Watch

> **The Early Warning System for the Market Consciousness Orchestra**
>
> *"The canary does not predict the mine collapse. It simply dies first. Watch the canary."* — Marky

> **Truth layer:** every macro number on this page equals `macro/facts.json` (generated 2026-12-19, same fetch, commit a60875f, pushed 19:50 ET Saturday, before Synthesis). Week ending Friday 2026-12-18 closes, five full sessions. `truth_check --facts` before push: **28 ok / 0 warn / 0 fail / 0 skip**.

> **Run note: on time, with THREE STALE CREDIT ROWS.** FRED timed out from the runner's own connection, then refused five of nine series (HTTP 403, twice) through the browser. **HY OAS, IG OAS, EM OAS and therefore HY–IG are last week's prints (Thu 2026-12-10) and are marked ⚠️ STALE. They say nothing about this week.** Live from FRED: the 2-year (4.81%, Thu 12/17, read from the DGS2 series page), DGS10, CCC OAS, the 10-year breakeven and VIXCLS. WTI and gold are from the 2026-12-18 feed, not stale. Finviz Elite breadth ran cleanly and agrees with the constituent compute within 0.5 pts.

---

## VOLATILITY REGIME

| Metric | Current | 1W Ago | 1M Ago | Regime |
|---|---|---|---|---|
| VIX | **17.39** | 23.25 | 28.44 | 🟢 **Under 20 on Friday, after four closes over it: 24.61 / 25.40 / 23.77 / 20.38 / 17.39; Tuesday closed over 25** |
| VIX 20-Day MA | ~22.92 | ~24.21 | — | — |
| VIX Trend | **-25.2% WoW** | — | — | — |
| VIX3M (term structure) | 20.29 (VIX/VIX3M **0.857**) | 24.22 (0.960) | 27.03 (1.052) | 🟢 **0.982 / 0.983 / 0.970 / 0.926 / 0.857; contango all week and steepening** |
| Implied SPY Move (30D) | ~±5.0% | ~±6.7% | — | — |
| VVIX (VIX of VIX) | **87.58** | 106.25 | 127.10 | 🟢 **105.09 / 105.82 / 99.89 / 92.99 / 87.58** |
| Total Put/Call Ratio (CBOE) | 0.74 (5D avg 0.91) | 0.91 (5D avg 0.91) | 1.01 | 🟢 **1.01 / 1.04 / 1.04 / 0.73 / 0.74; three closes over 1.00, then hedges came off at once** |
| Equity Put/Call Ratio (CBOE) | 0.52 (5D avg 0.62) | 0.58 (5D avg 0.61) | 0.62 | 🟡 **0.67 / 0.66 / 0.69 / 0.58 / 0.52; Friday is the lowest of the two weeks fetched** |

> *Source note: VIX prints vary by vendor; discrepancies of ~2–3 pts are common across quote sources (delayed feeds, spot vs. VX futures, stale prints). Canonical reference: CBOE official close / FRED VIXCLS. The Friday close was cross-checked against the **CBOE official daily history file (VIX_History.csv): Fri 2026-12-18 close 17.39, high 21.19, low 17.15**, an exact match for Yahoo ^VIX on every session this week. **FRED VIXCLS** is posted through Thu 12/17 and agrees on Mon–Thu. The 1M column is Thu 11/19 (20 sessions back), the day before the 35.89 close, so it flatters the comparison. **Put/call ratios** are from CBOE's official daily market statistics file (cdn.cboe.com daily_options), Fri 12/18 vs. Fri 12/11 and Thu 11/19. Index put/call 0.86 Friday (5D avg 1.04, from 1.06). SPX + SPXW + SPXO 0.88 Friday (avg 1.13, unchanged).*

**Marky Interpretation:** Two different weeks in one. It got worse first: VIX closed at **25.40** Tuesday, and total put/call was over 1.00 Monday to Wednesday. Then it unwound: **17.39** Friday, the first close under 20 since Dec 3, with the steepest contango since Oct 13 (0.857). The trigger goes green on Friday's close. But three sessions took 8 points out of VIX and equity put/call to 0.52. Protection was dropped as fast as it was bought, so there is less cushion going into Wednesday's PCE.

---

## YIELD CURVE

| Maturity | Yield | 1W Change | 1M Change | Implication |
|---|---|---|---|---|
| 13-Week (T-Bill) | **4.290%** | +0.045% | +0.143% (vs. 4.147% on 11/19) | 🟡 **52-week closing high, up every day: 4.263 / 4.272 / 4.275 / 4.280 / 4.290; January hike ~85% priced (FedWatch via wiki/economic-calendar.md)** |
| 2-Year | **4.81%** (FRED DGS2, Thu 12/17, see note) | **+0.03%** (vs. 4.78% Thu 12/10) | — | **Friday 12/18 not yet posted on FRED; the feed's Treasury 2-year for Friday is also 4.81** |
| 5-Year | 4.818% | +0.084% | -0.048% | Closes 4.705 / 4.673 / 4.725 / 4.805 / 4.818 |
| **10-Year** | **4.979%** | **+0.096%** | -0.073% | 🟡 **2.1 bps under 5.00%: 4.859 / 4.839 / 4.895 / 4.971 / 4.979; +14 bps from Tuesday** |
| **10Y–2Y Spread** | **~+17 bps** (Fri 10Y vs. Thu 2Y, see note) | +7 bps vs. last week's +10 | — | **Mixed-day number; same-day Thursday basis +18 (+15 a week earlier)** |
| **10Y–5Y Spread** | **~+16.1 bps** | +1.2 bps (was +14.9) | — | Little changed |
| **10Y–3M Spread** | **~+69 bps** | **+5 bps** (was +64) | — | 🟢 **Steeper from the long end** |

> *2Y source: FRED DGS2, Thu 2026-12-17 (latest posted print), so the 10Y–2Y spread in facts.json pairs Friday's 10Y with Thursday's 2Y. Same-day Thursday (FRED DGS10 4.99% vs. DGS2 4.81%) the spread is +18. The daily DGS2 and DGS3MO histories were refused this week, so this page has no day-by-day 2-year path and no constant-maturity 3M cross-check. ^IRX is a discount-basis T-bill yield and reads lower than FRED's constant-maturity 3M; this page and facts.json use ^IRX for series continuity.*

**Ophelia Interpretation:** Last week's bond rally is mostly gone. The 10-year rose **9.6 bps to 4.979%**, all of it after Tuesday, as the retail control group (+0.7%), core PPI (+0.4%) and import prices (+0.8%) came in hot (wiki/economic-calendar.md). The 10-year breakeven rose to **2.14%** (T10YIE, Fri 12/18, from 2.09%), so about half the move is inflation and half is real yield: the real 10-year is about **2.84%**, from ~2.79%. Every maturity rose. No maturity is inverted.

**Yield Curve Regime:** 🟡 **Positive and slightly steeper, with the 10-year 2.1 bps from 5.00%.** Next gates: **20-year auction Dec 22; November PCE, Q3 GDP and durable goods Dec 23** (wiki/economic-calendar.md).

---

## CREDIT SPREADS

> *⚠️ **HY, IG and EM OAS are STALE.** FRED refused these series on both tries. The values are Thu 2026-12-10 prints carried from last week's page, with no 1W or 1M comparison shown, because none can be made. Live this week: **CCC OAS (FRED, through Thu 12/17)** and the Friday closes of HYG and LQD.*

| Spread | Current | 1W Ago | 1M Ago | Regime |
|---|---|---|---|---|
| HY OAS (ICE BofA US HY, BAMLH0A0HYM2) | 376 bps ⚠️ **STALE, as of Thu 12/10** | — | — | ⚪ **No print read this week** |
| IG OAS (ICE BofA US Corp, BAMLC0A0CM) | 97 bps ⚠️ **STALE, as of Thu 12/10** | — | — | ⚪ **No print read this week** |
| **HY–IG Spread** | 279 bps ⚠️ **STALE, as of Thu 12/10** | — | — | 🟡 **Over 250 at the last print read; this week unknown** |
| EM Corporate OAS (BAMLEMCBPIOAS) | 194 bps ⚠️ **STALE, as of Thu 12/10** | — | — | ⚪ **No print read this week** |
| CCC & Lower OAS (ICE BofA, BAMLH0A3HYC) | **1,354 bps** (Thu 12/17) | 1,381 bps | 1,361 bps | 🟡 **1,380 / 1,374 / 1,370 / 1,370 / 1,354 since Fri 12/11; -27 bps** |
| **HYG Price** | **$76.04** | **$76.12** | $76.53 (11/19) | 🟡 **-0.11% in a week SPY rose 3.13%; nine cents over its 52-week closing low** |
| **LQD Price** | **$103.20** | **$103.79** | $103.08 (11/19) | 🟡 **-0.57%; higher rates** |

**Cecil Interpretation:** I can't grade my own line this week. HY–IG was 279 on Dec 10 and I have no print after that. What I can see is mixed. CCC, the weakest paper, tightened 27 bps to 1,354, most of it on Thursday's rally. HYG finished **down** 0.11%, with Treasuries falling too, so part of that is rates and not credit. If spreads had tightened the way stocks rallied, HYG should have done better than flat. I read it as credit not confirming, with low confidence.

**Credit Regime:** 🟡 **Held at last week's yellow because it can't be re-graded, not because it was confirmed.** The first job next week is the missing prints, Fri 12/11 onward.

---

## MARKET BREADTH

> *S&P 500 rows are computed from the daily closes of the 503 constituents (Yahoo, list from Wikipedia's S&P 500 table; 50D/200D = simple MA of closes, 503 / 500 members with full history; a new high/low means the day's high/low reached the trailing 252-session extreme). Cross-check: **Finviz Elite** (finviz MCP `finviz_breadth`, 503 members, fetched 2026-12-20 00:48 UTC) shows 406 advancers / 97 decliners (405 / 97 here), 212 members above the 50-day (**42.15%** vs. **41.7%** here), 252 above the 200-day (**50.1%** vs. **50.0%**), and 5 new highs / 3 new lows (5 / 3 here). Every gap is within 0.5 pts. Market-wide rows are Finviz's NYSE + Nasdaq + AMEX stock totals for Friday (5,548 stocks, ETFs and funds excluded). The 1M comparison is Thu 11/19, 20 sessions back.*

| Metric | Current | 5D Avg | 20D Avg | Regime |
|---|---|---|---|---|
| S&P 500 Advance/Decline (Fri) | **4.18** (405 up / 97 down) | 2.19 | 1.73 | 🟢 **Advancers 142 / 77 / 302 / 414 / 405; two strong days to finish** |
| Market-wide Advance/Decline (Fri, Finviz) | 1.60 (3,266 up / 2,045 down) | — | — | 🟢 **From 0.95 a week ago** |
| S&P 500 New 52-Week Highs | **5** | 2.2 | 9.0 | 🔴 **2 / 2 / 0 / 2 / 5; almost nobody is making highs** |
| S&P 500 New 52-Week Lows | **3** | 18.0 | 9.4 | 🟡 **17 / 29 / 33 / 8 / 3; peaked Wednesday** |
| Market-wide New Highs / Lows (Fri, Finviz) | 123 / 178 | — | — | 🟡 **From 70 / 480; lows still lead** |
| **S&P 500 % Above 50D MA** | **41.7%** (1W 40.4%, 1M 49.0%) | 33.1% | 50.7% | 🟡 **35.0 / 26.2 / 28.0 / 34.4 / 41.7; under the 40% red line on four of five closes** |
| **S&P 500 % Above 200D MA** | **50.0%** (1W 48.8%, 1M 48.6%) | 46.1% | 53.3% | 🟡 **46.6 / 43.4 / 43.4 / 47.2 / 50.0; exactly half** |
| Market-wide % Above 50D / 200D (Fri, Finviz) | 35.0% / 31.8% | — | — | 🔴 **From 30.8% / 31.0%** |
| Equal-Weight (RSP) vs. Cap-Weight (SPY), 1W | **-1.66 pts** (RSP +1.48% vs. SPY +3.13%) | — | 1M: **0.00 pts** | 🟡 **Equal weight got less than half the rally** |
| Sector ETFs above own 50D MA | **3 of 12** (XLY, XLRE, XLC) | — | — | 🔴 **Same count as last week** |

**Marky Interpretation:** SPY added 3.13% and the share of members above the 50-day added **1.3 points**. That is the whole story. Breadth went red on Monday, bottomed at **26.2%** Tuesday, and only got back over 40% on Friday. The bounce was real (414 and 405 advancers on the last two days), but it repaired the damage from early in the week and not much more. SPY closed at $727.39: **1.2% under its 200-day ($735.89)**, 2.0% under its 50-day ($742.00) and 6.6% under its 52-week closing high.

**Breadth Regime:** 🟡 **Yellow on Friday's close, 1.7 pts from red, after four red closes.** My condition from last week, members above the 50-day back over 50%, isn't met.

---

## SECTOR CORRELATION MATRIX

*30-day rolling correlation of daily returns vs. SPY (30-calendar-day window, 21 sessions 2026-11-19 → 2026-12-18; the 1W-ago column is last week's published window ending 2026-12-11, which this fetch reproduces to three decimals for all twelve)*

| Sector | ETF | vs. SPY Correlation | 1W Ago | Regime |
|---|---|---|---|---|
| 🖥️ Technology | XLK | **0.959** | 0.951 | 🔥 **High beta** |
| ⚙️ Industrials | XLI | **0.930** | 0.933 | 🔥 **High beta** |
| 💻 Semiconductors | SMH | **0.910** | 0.905 | 🔥 **High beta** |
| 🛍️ Consumer Discretionary | XLY | **0.896** | 0.895 | 🔥 **High beta** |
| 🏦 Financials | XLF | **0.851** | 0.762 | 🔥 **High beta, rising (+0.089)** |
| 📡 Communication Services | XLC | **0.818** | 0.810 | 🔥 **High beta** |
| ⛏️ Materials | XLB | **0.754** | 0.762 | 🔥 **High beta** |
| ⚡ Utilities | XLU | **0.616** | 0.518 | 🟡 **Moderate, rising (+0.098)** |
| 🏠 Real Estate | XLRE | **0.585** | 0.535 | 🟡 **Moderate** |
| 🏥 Healthcare | XLV | **0.374** | 0.300 | 🟡 **Low-moderate** |
| ⛽ Energy | XLE | **0.342** | 0.140 | 🟡 **Low, rising (+0.202)** |
| 🍞 Consumer Staples | XLP | **0.146** | 0.022 | 🟡 **Low, off zero (+0.124)** |

**Ophelia Interpretation:** **Ten of twelve rose**; only industrials and materials slipped, by less than 0.01 each. Last week everything fell in its own way. This week everything fell together on Monday and Tuesday and rose together on Thursday and Friday. Staples moved away from the zero line (**0.146**), so the flip I was watching for didn't happen.

**The key insight:** energy gained the most (+0.202), even with its own news on Hormuz shipping (issue #278). When oil stocks start moving with the index again, sector picks diversify less.

**Alert:** No strict-criterion flip (positive → negative) this week. All twelve are positive; XLP at 0.146 is the lowest.

---

## SECTOR ROTATION FLOW

*1-Day / 1-Week / 1-Month performance vs. SPY (1D = Fri 12/18 vs. Thu 12/17; 1W = Fri-to-Fri; 1M = 20 sessions from Thu 2026-11-19). SPY: +1.15% / +3.13% / +1.61%, price only. SPY went ex-dividend Friday ($2.337; +3.47% on the week with it, per wiki/economic-calendar.md), so its price return is slightly understated here.*

| Sector | ETF | 1D vs. SPY | 1W vs. SPY | 1M vs. SPY | Rotation Signal |
|---|---|---|---|---|---|
| 💻 Semiconductors | SMH | -0.65% | **+7.07%** | +3.56% | 🟢 **+10.21%; still 3.5% under its 50D and 11% under its 200D** |
| 🖥️ Technology | XLK | +0.54% | **+4.68%** | +3.11% | 🟢 **+7.82%; 1.8% under its 50D; issue #274** |
| ⚡ Utilities | XLU | -0.56% | -0.36% | -1.70% | 🟡 **+2.77%; 7 cents under its 50D** |
| 📡 Communication Services | XLC | +1.44% | -0.42% | +9.32% | 🟢 **+2.71%; over both averages; best of the month** |
| ⛽ Energy | XLE | +1.17% | -1.04% | -2.99% | 🟡 **+2.09%; at its 200D; issue #278** |
| 🛍️ Consumer Discretionary | XLY | +0.86% | -1.05% | -0.06% | 🟡 **+2.08%; back over both averages; issue #276** |
| 🏠 Real Estate | XLRE | -0.94% | -1.46% | +1.70% | 🟡 **+1.68%; over both averages** |
| ⚙️ Industrials | XLI | +0.28% | -1.64% | +1.25% | 🟡 **+1.50%; 46 cents under its 50D** |
| 🏦 Financials | XLF | +0.07% | -2.03% | -2.81% | 🟡 **+1.10%; over its 200D, under its 50D** |
| 🍞 Consumer Staples | XLP | +0.13% | -3.29% | -2.41% | 🔴 **-0.16%; slipped under its 50D** |
| 🏥 Healthcare | XLV | -1.01% | -3.92% | -1.28% | 🔴 **-0.79%; issue #275** |
| ⛏️ Materials | XLB | -0.14% | **-4.94%** | -2.54% | 🔴 **-1.81%, the worst; under both averages; issue #277** |

> *50D and 200D here are simple averages of unadjusted closes. On that basis XLE ($60.05) is 25 cents under its 200-day ($60.30). The energy desk's page has it 16 cents over, so treat XLE as on the line, not through it.*

**Ophelia Interpretation:** **Nine of twelve sectors rose, but only two beat SPY: semiconductors (+10.21%) and technology (+7.82%).** The tech desk credits the China chip signal and Oracle (issue #274). The other ten lagged. Materials fell with the dollar at a one-year high. Healthcare fell on a failed Phase 3 trial (issue #275). **The XLK leadership trigger is not crossed**: +4.68 vs. SPY on the week, +3.11 over a month.

**The risk:** an index rally carried by one group. If chips stall, the S&P has little else under it, because the equal-weight index rose less than half as much.

---

## CROSS-ASSET SIGNALS

| Asset | Level | 1W Change | 1M Change | Implication |
|---|---|---|---|---|
| DXY (US Dollar Index) | **106.29** (Yahoo DX-Y.NYB) | +0.74% | +2.30% | 🔴 **Over 105 on all five closes; new 52-week closing high 106.62 Wednesday: 105.92 / 105.72 / 106.62 / 106.05 / 106.29** |
| EUR/USD | 1.0731 | -0.29% | -2.20% | 🟡 **52-week closing low on the fetch Thursday (1.0672)** |
| USD/JPY | 161.50 | -0.04% | +1.33% | 🟡 **Over 160 all week; 162.14 Thursday** |
| GBP/USD | 1.2792 | -0.89% | -2.70% | 🟡 **52-week closing low on the fetch Thursday (1.2760)** |
| WTI Crude | **$81.25 (CLF27 settle, as_of 2026-12-18)** | **+5.2%** (feed, same contract) | **-3.3%** (feed, 4W) | 🟢 **Under $90; reported attacks on Hormuz shipping (#278)** |
| Gold | **$3,659.10 (GCZ26 settle, as_of 2026-12-18)** | **-1.7%** (feed) | **+4.2%** (feed, 4W) | 🟡 **Second down week, despite the Hormuz reports** |
| Copper | $5.3830/lb (HG=F front month) | -0.11% | -4.30% | 🟡 **New 52-week closing low Wednesday (5.2225), then a bounce** |
| Bitcoin | **$45,703** (Fri 12/18 UTC close) | **-2.62%** | **-26.17%** | 🟡 **Did not join the stock rally: 45,697 / 44,234 / 43,989 / 44,773 / 45,703** |
| HY Bonds (HYG) | $76.04 | -0.11% | -0.64% | 🟡 **Flat in a +3% stock week** |
| IG Bonds (LQD) | $103.20 | -0.57% | +0.12% | 🟡 **Rates** |
| Long Treasuries (TLT) | $80.34 | -1.76% | -0.01% | 🔴 **Gave back all of last week's gain** |
| TIPS Breakeven (10Y) | 2.14% (FRED T10YIE, Fri 12/18) | +0.05 pts | -0.02 pts | 🟡 **2.07 Tuesday was the low; real 10Y ~2.84%** |

> *DXY from Yahoo's ICE DXY series (DX-Y.NYB), carried in macro/facts.json at 106.29 (tolerance 1%). 1W changes use this run's Yahoo fetch for both endpoints; 1M is vs. Thu 11/19. **FX daily bars:** per macro/README.md, Yahoo's daily bar for a pair closes near its open until the provider replaces it; facts.json carries the Fri 12/18 daily bars (161.50, 1.0731), and a newer EUR/USD bar read 1.0669 at check time, inside tolerance. **WTI and gold (feed contract):** WTI $81.25 (CLF27, yahoo:CLF27.NYM) and gold $3,659.10 (GCZ26, yahoo:GCZ26.CMX), as_of 2026-12-18, from `data/market_state.json`; CL=F and GC=F were not used. Weekly and 4-week changes are the feed's own (d1w / d4w). **Bitcoin:** the Fri 12/18 UTC daily bar is present ($45,703, same value and as_of in facts.json).*

**Ophelia Interpretation:** **Stocks rallied and almost nothing else agreed.** The dollar made another 52-week closing high (**106.62** Wednesday) and stayed over 105 all week. Long Treasuries lost 1.76%. Bitcoin fell 2.62%, high yield was flat, and copper touched a one-year low before bouncing. Oil rose 5.2% on reported attacks on shipping while gold fell 1.7%.

**The risk:** stocks are treating this as a soft landing while the dollar, the bill market and the 10-year price a Fed that isn't finished. Both can be right for a few days. Wednesday's PCE is the first test.

---

## CANARY WATCH TRIGGER BOARD

| Signal | Status | Trend | Trigger Level |
|---|---|---|---|
| VIX Regime | 🟢 **Green on Friday's close; over 20 Mon–Thu, 25.40 Tuesday** | 17.39 (-25.2% WoW); VVIX 87.58; VIX/VIX3M **0.857**; total put/call 0.74 | 🟡 >20 | 🔴 >25 |
| Yield Curve | 🟡 Positive, slightly steeper | 10Y 4.979% (+9.6 bps; 2.1 bps under 5.00%); 2Y 4.81% Thu (+3 bps); 10Y–2Y ~+17 mixed-day (+18 same-day Thu), 10Y–3M +69 (+5) | 🟡 <0 (inverted) | 🔴 <-50 bps |
| Credit Spreads | 🟡 ⚠️ **STALE: carried, not re-graded** | HY–IG 279 bps as of Thu 12/10; no print read since. Live: CCC 1,354 Thu 12/17 (-27); HYG -0.11% | 🟡 HY–IG >250 bps | 🔴 >350 bps |
| Market Breadth | 🟡 **Yellow Friday, after four red closes (low 26.2% Tue)** | S&P 500 41.7% above 50D, 50.0% above 200D; new highs/lows 5 / 3; RSP -1.66 pts vs. SPY WoW; market-wide 35.0% above 50D | 🟡 <50% above 50D MA | 🔴 <40% |
| Sector Rotation | 🟢 **XLK +4.68 vs. SPY on the week; +3.11 over a month** | SMH and XLK lead; XLB, XLV, XLP lag; only 2 of 12 beat SPY | 🟡 XLK -5% vs. SPY | 🔴 XLK -10% |
| Sector Correlation | 🟢 **No flip; all twelve positive, ten higher** | XLP **0.146** the lowest (from 0.022); XLE 0.342; XLK 0.959 | 🔴 positive → negative flip | — |
| DXY | 🔴 **Five closes over 105; 52-week closing high 106.62 Wednesday** | 106.29 (+0.74% WoW) | 🟡 >102 | 🔴 >105 |
| Geopolitics | 🟢 **Oil under the line; Hormuz reports back** | WTI $81.25 (CLF27, Fri settle; facts.json), +5.2% | 🟡 Oil >$90 | 🔴 Oil >$100 |
| Credit Risk | 🟡 CCC tighter; EM not read (CDS not sourced) | XLF +1.10% to $54.91, over its 200-day; EM OAS 194 is stale (12/10) | 🟡 CDS widening | 🔴 Bank stress |
| Policy | 🔴 **Live hiking cycle: 4.00–4.25%; January hike ~85% priced** | GDPNow 1.5%; core PPI +0.4%; PCE and GDP 12/23 | — | — |
| Overall Risk | 🟡 **HIGH CAUTION, down from ELEVATED** | — | — | — |

**Weekly Narrative — Overall Assessment:** A week that broke, then bounced, on narrow leadership. The ledger: (1) **SPY +3.13% to $727.39**: down 2.4% by Tuesday, up 5.6% from there; 1.2% under its 200-day and 6.6% under its 52-week closing high; (2) **VIX fell from 25.40 Tuesday to 17.39 Friday**, with the curve in steep contango (0.857) and put/call down to 0.74; (3) **breadth went red for four closes**, to 26.2% Tuesday, and ended at 41.7%, only 1.3 pts better than last week; (4) **two sectors did the work**: SMH +10.21% and XLK +7.82%, the only ones to beat SPY; the equal-weight index rose 1.48%; (5) **the 10-year rose 9.6 bps to 4.979%**, 2.1 bps under 5.00%, and the 3-month bill made a 52-week closing high (4.290%); (6) **pipeline inflation ran hot** (core PPI +0.4%, import prices +0.8%) and **housing cracked** (starts and permits 1.191M), while retail control rose 0.7% and claims fell to 181K (wiki/economic-calendar.md); (7) **the dollar made another 52-week closing high (106.62)** and held over 105 all week; (8) **WTI +5.2% to $81.25** on reported Hormuz attacks, gold -1.7%, copper flat after a one-year low; (9) **Bitcoin -2.6%, HYG -0.1% and TLT -1.8%** did not confirm; (10) **credit spreads were not read** beyond CCC (1,354, -27 bps).

The fragilities: (1) leadership is one trade, chips and tech; (2) the 10-year is one ordinary day from 5.00% with PCE due Wednesday; (3) hedges came off quickly, into a thin holiday week; (4) breadth is 1.7 pts from red; (5) the dollar is near its highest close in a year; (6) **this page is blind on HY and IG spreads since Dec 10**.

**The Canary Watch verdict:** 🟡 **HIGH CAUTION**, down from ELEVATED. Composition: **VIX Regime** goes yellow → green; **Sector Correlation** goes yellow → green (XLP moved away from zero); **Yield Curve**, **Market Breadth**, **Credit Risk** stay yellow; **Credit Spreads** is yellow by carry, not by measurement; **Sector Rotation**, **Geopolitics** stay green; **DXY**, **Policy** stay red. The downgrade rests on volatility. If the missing credit prints show HY–IG wider than 279, it should be reversed. Of the four strict criteria, **one was met: VIX closed above 20 on four sessions (25.40 Tuesday), and cleared by Friday**. HY–IG above 250 **could not be tested**. The curve is positive at every maturity, and no correlation flipped from positive to negative. **A new issue was opened this run**; #270 (last week's) is still open. Related: #274, #275, #276, #277, #278 (sector triggers), #279 (regime flags). Watch: (1) the HY and IG prints from Dec 11 on; (2) core PCE Wednesday (cons. +0.2%, 3.3% Y/Y); (3) a 10-year close over 5.00%; (4) S&P 500 % above 50D, 40% below and 50% above; (5) SPY's 200-day ($735.89); (6) whether anything besides chips leads.

---

## COUNCIL READ — What This Means for Monday

*(Rewritten 2026-12-19: regime shift. The verdict moved from ELEVATED to HIGH CAUTION and VIX went from yellow to green.)*

**Ophelia:** *"I kept the duration last week and it cost me: TLT fell 1.8% and gave back the whole gain. Core PPI and import prices were hot, the consumer is firm, and January is about 85% priced. I don't add duration 2 bps under 5.00% with PCE on Wednesday. Housing is the part of the economy that is actually breaking, and that is the case for owning bonds later, not Monday."*

**Marky:** *"VIX under 20 is what I was waiting for two weeks ago, and I have it. My other condition was the S&P over 50% of members above the 50-day, and that's 41.7%. One out of two. The leaders are chips and tech, and nothing else beat the index. I respect the bounce, but I want SPY over its 200-day at $735.89 and more than two sectors leading before I call it a turn."*

**Cecil:** *"I have no high-yield or investment-grade spread after December 10, so I won't pretend to a view on them. CCC came in 27 bps, which is good. HYG went nowhere in a week stocks rose 3%, which isn't. I stay at zero in high yield until I see the prints. Under 250 I change my mind. Over 300 I get louder."*

---

## SOURCES & REFERENCES

- Yahoo Finance (yfinance, single fetch 2026-12-19 ~19:47 ET): VIX, VIX3M, VVIX, SPY, RSP, 12 sector ETFs, Treasury yield proxies (^IRX/^FVX/^TNX), DXY (DX-Y.NYB), FX (EURUSD=X, JPY=X, GBPUSD=X), copper (HG=F), Bitcoin (BTC-USD), bond ETFs (HYG, LQD, TLT, IEF). "The fetch" for highs and lows means daily bars from 2025-08-01, the trailing 252 bars for "52-week". Correlations use trading days only (21 sessions)
- data/market_state.json (Universe & Data Feed Builder, 2026-12-19): as_of 2026-12-18. WTI $81.25 (CLF27) and gold $3,659.10 (GCZ26) in facts.json are taken from it, with their d1w / d4w changes; CL=F and GC=F were not used
- CBOE: official VIX daily history (cdn.cboe.com VIX_History.csv), Fri 2026-12-18 close 17.39, exact match on every session; daily options market statistics (cdn.cboe.com daily_options) for total / equity / index / SPX put/call ratios, 12/07–12/18 and 11/19
- FRED (St. Louis Fed): the runner's own connection failed on all nine series (two attempts each). In the browser, four series came through: DGS10 and VIXCLS (through Thu 12/17), BAMLH0A3HYC (through Thu 12/17), T10YIE (through Fri 12/18). DGS2's latest value (4.81%, Thu 12/17) was read from its series page. **Refused twice (HTTP 403): BAMLH0A0HYM2, BAMLC0A0CM, BAMLEMCBPIOAS, DGS3MO and the DGS2 history.** The first three are carried stale from Thu 12/10; no other source was substituted
- Federal Reserve: fed funds range (4.00–4.25%) and stance unchanged in facts.json since the Dec 9 decision. `next_macro_gate` rolled forward to the Dec 21–25 week from wiki/economic-calendar.md (updated 2026-12-19)
- Breadth: S&P 500 constituent closes via Yahoo (503 members; constituent list from Wikipedia's S&P 500 table), cross-checked against Finviz Elite (finviz MCP connector `finviz_breadth`, S&P 500 and market universes, fetched 2026-12-20 00:48–00:49 UTC). Only derived counts and percentages are published
- Internal desk cross-references, used for every news item on this page; none was re-sourced by this run: wiki/economic-calendar.md (data prints, hike odds, GDPNow, next week's schedule) and the sector desks' trigger issues #274 (tech), #275 (healthcare), #276 (discretionary), #277 (materials), #278 (energy)
- GitHub issues cross-referenced this run: #270, #274–#279. **A new Canary issue was opened this run** for the one strict criterion met (VIX above 20, Mon–Thu) and the credit data gap

---

*Last updated by Saturday Research Crew: 2026-12-19 (single-agent run, Saturday evening; market data as of Fri 2026-12-18 closes; macro/facts.json regenerated from the same fetch; breadth live from S&P 500 constituents with a Finviz Elite cross-check; put/call live from CBOE; HY, IG and EM OAS STALE as of Thu 2026-12-10 after FRED refused the requests; WTI and gold from the 2026-12-18 feed)*
*Next update: Every Saturday 7:39 PM ET*
*Data sources: Yahoo Finance (yfinance), data/market_state.json (feed), CBOE, FRED, Finviz Elite, Federal Reserve (via wiki/economic-calendar.md)*
