# Weekly Council Synthesis — Week Ending Friday, December 11, 2026

> ✅ **DATA FRESHNESS (STEP 0a INPUT GUARD, then STEP 0, both checked first). ALL FIVE GUARD CHECKS PASSED AT FIRST LOOK; NO WAIT. ALL FIFTEEN WIKIS ARE FRESH AND THE TRUTH LAYER IS CURRENT. THIS JOB RAN LATE: scheduled Saturday 2026-12-12 20:26 ET, run Sunday 2026-12-13 from ~22:27 ET, after a session interruption that also delayed every Claude-side upstream job.**
>
> - **Input guard.** (1) `data/market_state.json` as_of **2026-12-11**, the week's last session (five full sessions; re-derived 22:07 ET after the US2Y backfill). (2) `macro/facts.json` generated **2026-12-13** (Canary Watch, commit bdaf28c, pushed 22:20 ET Sunday). (3) No `stale: true` on WTI or gold: both are the feed's Dec 11 contract settlements (CLF27 **$77.20**, GCZ26 **$3,720.60**). (4) All fifteen wikis stamped on or after Dec 11. (5) `logs/cron.log` shows a START and an END for Grids A, B and C (Friday night), the feed builder (Sun 21:39–22:05), Semis + Economic Calendar (–22:18), Earnings Surveillance (–22:17) and Canary Watch (–22:34); nothing was in flight when this job started. **Canary's and Earnings' own pages say "Synthesis will have read last week's page"; that was true of the Saturday slot, which never fired. This page was built after all of them landed, on this week's inputs.**
> - **Fresh, stamped 2026-12-11 (Friday-night runs, Friday bars):** tech, financials, healthcare, industrials (Grid A); consumer-discretionary, consumer-staples, materials, real-estate (Grid B); utilities, energy, communication-services (Grid C). **Fresh, stamped 2026-12-13:** semiconductors, economic-calendar, earnings-surveillance, canary-watch. **No wiki is over the 7-day line. No stale page.**
> - **Every macro number below equals facts.json:** 10Y **4.883%**, 5Y **4.734%**, 2Y **4.78%**, 3M **4.245%**, 10Y–2Y **+10**, 10Y–3M **+64**, VIX **23.25**, SPY **$705.29**, DXY **105.51**, EUR/USD 1.0762, USD/JPY 161.56, WTI **$77.20** (CLF27), gold **$3,720.60** (GCZ26), copper **$5.389**, BTC **$46,930**, HYG **$76.12**, LQD **$103.79**, fed funds **4.00–4.25%** (hiked Dec 9), stance **Hike**. All twelve sector ETF closes and week changes on the sector pages match facts.json to the cent.
> - **Fields to read twice.** The **2Y (4.78%) is FRED's Thursday Dec 10 print**, so **10Y–2Y +10** pairs Friday's 10-year with Thursday's 2-year; same-day Thursday is **+15**, and Grid A's Treasury par curve (2Y 4.74%, 10Y 4.88%) gives **+14**, the figure the feed also carries. **Credit rows are Thursday's** (HY OAS **376**, HY–IG **279**); Friday posts Monday. **WTI and gold** on the Grid A/B/C pages are Friday-evening continuous reads ($76.95 WTI, gold ~$3,744–$3,753); facts.json carries the settlements. Section 7 has every variant.

---

## 1. CECIL'S SYNTHESIS — Fundamentalist Lens

**The week's valuation story: the market priced the customer, not the product.** Broadcom reported revenue up **97%**, EPS **$3.91 vs $3.83**, guided above, and rose **10.6%**: the best week of the fifty tracked names (earnings). NVIDIA filed the 10-Q it had delayed, with no retrospective change, and fell **8.1%** anyway, because the filing flagged possible "material" fines and the company plans to rent out Vera Rubin systems instead of selling them (StoneX: about $31B of revenue in question). Semis' Cecil: *"Broadcom nearly doubled revenue with customers who pay cash."* Tech's: *"Broadcom at 11 times is what quality looks like here, but not after a 9% day."* **TSMC's November revenue rose 63.5% Y/Y and the stock fell 7.7%.** That is not a demand problem; it is a financing discount applied to whoever depends on borrowed money.

The same discount crossed into the good-news names outside tech. **Lilly** had a Phase 3 win over its own Zepbound, a $30B buyback, a 15% dividend raise and an FDA approval for its GLP-1 pill, and fell **3.5%**. **Cigna** said it would reaffirm 2026 EPS of at least $30.60 and fell 5.4%. **Costco** beat by 14.5% on the earnings page but was "$4.93 underlying, in line" on the staples page, at 42x, and fell 5.1%. Across Finviz's 13 $10B+ reporters, 11 beat and the average day was **+2.5%** while the index fell 3.2%: **the numbers held; the multiples did not.**

**Value against traps, across the Grid.**
- **Cheap and on the list:** **Comcast at 7.5x and 5.0%**, first for a starter near its 20-day ($25.54), "not on the upgrade day." **Exxon at 12.3x**, 21% to target, first in energy, "not bought under its 200-day." **ETN at 19.5x**, still first in industrials, still not started. **Prologis**, 22% under target, add at the 50-day. **SRE at 13.9x**, 26% to target. **Lilly at 27.0x**, "watching, not buying." **Booking at 12.7x**, the only big discretionary name that rose. **GIS at 10.1x and a 7.7% yield** into Thursday. **Sysco** 17% under target on no news.
- **Cheap and trapped:** **STLD 8.8x, NUE 10.4x**, 20–30% under targets after -10.3% and -8.3% on no news: "I'd buy them; the rule says no" (DXY restriction). **Banks: C 8.2x, BAC 8.8x, WFC 9.5x, JPM 11.8x**, "cheap for a reason this week: a flatter curve." **NVIDIA 7.7x forward / 13.7x trailing**, a pass until rentals show up in reported revenue. **Dow at $25.61 and 5.2%** after -13% "I can't explain." **MU 10.2x trailing** into Thursday: "the peak or the middle."
- **Priced, not chased:** **Tesla at 161x** after -15%: "the merger was the story holding it up." **Charter** 10% over its target after +17%. **REGN** over its target at a record. **ED** over its target.

**Dividend-yield spreads that matter.** The 10-year at **4.883%** and the bill at **4.245%** set the bar. The carry gaps all *narrowed* this week because the 10-year fell: **XLU 2.78% → -210bp** (from -224), **XLP 2.41% → -247bp** (from -261), **XLRE 3.30% → -158bp** (from -172). Two of the three still fell hard, so the yield argument did not hold a buyer. What competes with bills: **Verizon 5.9% (~100bp over the 10-year)**, **GIS 7.7%**, **Altria 5.7%**, **Realty Income 5.6%**, **Dow 5.2%**, **Avista 5.1%**, **Comcast 5.0%**, **CCI and KMB 4.9%**. Bills still beat every sector ETF yield on the Grid.

**His book, marked by the pages.** Up: **GE +21.2%**, **VZ +15.1%**, **TMUS +8.0%**, **LMT third +7.6%**, **O 4.8% in the money**, **DTE +3.1%**, **PPG 12% over basis**. Down: **LRCX third -20.8%** ("it was early"), **VST -17.5%** ($112.89 line held), **UNH -16.0%**, **SLB -15.9%** ("Monday decides it"), **NFLX half -13.0%**, **ELV -12.0%**, **EOG -7.0%**, **CVS third -4.4%**, **AXP** 6.0% under its 200-day add line. CAT held at 16.5x without an add until he knows how much backlog looks like Monarch. **He adds to nothing this week, again, on seven pages.**

---

## 2. MARKY'S SYNTHESIS — Technician Lens

**A failed rally, then a distribution day.** SPY closed **$705.29, -3.13%**: -0.95% Monday, up Tuesday and Wednesday to $724.75, then **-2.93% Thursday** to $703.50 on an in-line CPI, and +0.25% Friday. Canary: *"This week they broke."* S&P members over their 50-day fell from **64.1% to 40.4%**, 0.4 points from red; over the 200-day **48.8%**. **Only 29 of 503 rose Thursday.** New lows beat new highs 17 to 3, market-wide 480 to 70. RSP lagged SPY by 0.45 points: the selloff was broad, not a few giants. SPY is **4.1% under its 200-day ($735.34)** and 5.8% under its 50-day ($748.92).

**Volatility spiked; it did not panic.** VIX over 20 on all five closes, **26.23 Thursday** with VIX/VIX3M at **1.015** (backwardation for one close), then 23.25. Put/call never crossed 1.00 and the equity ratio stayed near 0.6. Canary's read: "a volatility spike, not a panic. Thursday is the warning."

**The stops did the week's work.** Eight Marky exits on the Grid:
- **SMH** Monday on a gap through **$418.41** (half from $460.18, about -9.1%).
- **XLI** second third Monday at **$166.91** under the 50-day.
- **XLF** add Thursday on the close under the 50-day ($54.67).
- **XLV** both halves Thursday at **$179.64** (under $181.30 and the 50-day).
- **XLB** Thursday at **$49.75** (-$1.46 from $51.21).
- **XLY** Thursday at **$114.36** (-$2.57 from $116.93).
- **XLU** Friday at **$42.82** (-3.8% from $44.50).
- **XLE** Friday on the close under the 200-day, **$58.82** (-5.7% from $62.38).

One add: **XLC's second half filled Tuesday at $111.77** over the 200-day. Net: **long full XLC, long XLRE, half XLP, core XLF, one-third XLI; flat XLK, SMH, XLB, XLE, XLV, XLU, XLY.** Last week eleven of twelve funds were long.

**The pattern across the Grid is Thursday.** XLK closed at the bottom 3% of its range on its only above-average volume day; XLF closed at its low on 1.2x volume, then again Friday; XLI closed at 4% of its range on 1.5x; XLE broke its 200-day Friday on double volume (60.7M). The exceptions held their lines: **XLRE held its 200-day by 22 cents Thursday**, **XLP is 36 cents over its 50-day**, **XLC held its 50-day**. XLV's drop came on light volume, "buyers leaving, not sellers rushing."

**Levels that matter (Friday closes).** XLK: $160.69 re-entry, $153.46 / $148.09–148.39 below. SMH: resistance **$435.76–440.79** (old support), support **$413.06–413.49** (tested twice). XLF: **200-day $54.06**, 25 cents under. XLI: **$155.81** stop, $162 "second distribution day" warning. XLE: **$59.82** 200-day; a close back over it this week is a failed breakdown. XLU: **$42.87** 50-day, then nothing to **$39.25**. XLV: **$177.07** November shelf. XLC: **$111.11** 200-day (13 cents over price), **$112.21** confirms.

**Correlations moved, but not into protection.** The cyclical core is one trade (XLK **0.951**, XLI **0.933**, SMH **0.905**, XLY **0.895**). The defensives' correlations fell because they lost money their own way: XLU **0.680 → 0.518**, XLV **0.426 → 0.300**, XLE **0.397 → 0.140** (oil's own story), **XLP 0.022**, one week from a flip.

---

## 3. OPHELIA'S SYNTHESIS — Macro Lens

**The regime, in the calendar's words: "inflation cooling, a Fed still leaning hawkish, and growth slowing underneath. That combination is how policy mistakes start."** The Fed hiked **25bp to 4.00–4.25%**, unanimously, as priced. The surprise was the dots: **2027 median 4.6% from 4.1%**, 2028 4.1%, longer run 3.4%. Waller said he backed 25bp over 50bp because the dot plot was "appropriately hawkish." The 3-year auction cleared **4.819%** (from 4.627%) before the meeting, a trigger hit.

**Inflation did what was asked.** November CPI landed on consensus: headline **-0.1% m/m, 3.7% y/y**; core **+0.2%, 2.9%**. That ends three hot core prints and clears the CPI flag. NY Fed one-year expectations fell to **3.5%** from 3.9%; unit labor costs **-2.0%**; breakevens slipped to **2.09%** (real 10-year ~2.79%). Goolsbee dissented in words ("getting worse"); Cleveland Fed's measure ran +0.3%.

**Growth broke in the data, not just the tape.** GDPNow **3.1% → 1.5%** in two days. Existing home sales **3.49M** vs 3.65M (a housing-flag trigger). NFIB 95.2 vs 98.5. Consumer credit **+$6.15B** vs $14B. Wholesale sales missed. The calendar's bias log: "consensus too high on the soft data, right on inflation."

**The bond market sided with growth.** The 10-year fell **13.9bp to 4.883%** in a hike week, the 5-year 12.5bp, the 30-year 11.1bp; the bill stayed pinned at **4.245%**. The curve flattened from the long end: **10Y–3M +64** from +80. The 10Y > 5.00% flag **cleared**. TLT +1.58%, LQD +0.53%: **Treasuries were the shelter, not the defensive sectors** (healthcare, staples and utilities pages all say so).

**Credit moved first.** HY OAS **376** (+28bp), CCC 1,381, **HY–IG 279**, the widest print of an eighteen-print run over 250; most of the widening came *before* Thursday's rout. HYG made a 52-week closing low Thursday in a week Treasuries rallied. Bloomberg: a CMBS class wiped out, Blue Owl shelving a $25B data-center sale; TD calling for an "AI credit bust" in 2027.

**The dollar went red.** DXY **105.51**, a 52-week closing high of 105.67 Thursday; EUR and GBP at one-year lows; USD/JPY over 160 all week. Copper **$5.389** (-3.39%), 0.11 over its 52-week closing low. Canary: "a hiking Fed, a one-year high in the dollar and falling commodity prices is how a slowdown gets exported."

**Oil lost its war premium.** WTI **$77.20 (-7.2%)** on reported Iran de-escalation (a House vote to curb involvement, a reported Israeli leadership change; secondary outlets, no primary-wire confirmation) plus U.S. crude and distillate builds. Natural gas rose about 11% the other way.

**The rotation story.** There wasn't one. **Eleven of twelve sector funds fell**; the leaders of the prior week (energy, utilities, materials, industrials) fell most; four sector trigger issues (#264–#267). The only gain was **XLC +2.73%**, and that was Meta and cable. Canary's verdict moved **HIGH CAUTION → ELEVATED**: two strict criteria met (VIX over 20 all week; HY–IG over 250), breadth green → yellow, DXY yellow → red. Calendar flags: **two** (VIX > 22 re-raised, NFP carried), down from three. Rates and inflation came off, and fear came back.

---

## 4. CONSENSUS SYNTHESIS

**Where all three agree.**
1. **No new equity size.** Cecil adds to nothing on seven pages; Marky is flat seven of twelve funds and long only where the lines held; Ophelia "raising cash, not deploying it" with SPY 4.1% under its 200-day. All three want the same thing first: a week when the index stops falling (utilities, healthcare, discretionary) and the S&P back over 50% of members above the 50-day (Canary).
2. **AI is being sorted by customer credit, not sold.** Semis, tech, industrials, utilities and real estate pages land on the same sentence: the market pays for AI revenue backed by the biggest balance sheets (Broadcom, Meta) and sells AI revenue that needs debt (NVIDIA renting, Oracle, CoreWeave -15%, Nscale's Monarch, CAT, GEV, CEG, DLR).
3. **The defensives did not defend.** XLU -5.85% (worst week in two years), XLP -3.61%, XLV -3.19%, all at or below SPY. Duration did the hedging.
4. **Bills first.** 4.245%, and the Fed says more.

**Where they disagree.**
- **What the 10-year's fall means.** Ophelia (calendar) finishes her duration add and real estate goes back to *normal size* on "a Friday 10-year under 5% with the fund over the 200-day." Tech's Ophelia calls it "a growth signal, not a relief signal"; financials go *cautious* on the flattening; utilities: "not a rate trade." Cecil (Canary) keeps IG duration but zero high yield. Marky trades only the lines.
- **Value vs trend.** Cecil sees Steel Dynamics at 8.8x, Citi at 8.2x, Exxon at 12.3x and regulated utilities at 14–17x and wants them; Marky is stopped out of every one of those funds and won't re-enter under the averages; Ophelia keeps the materials restriction on and cyclicals underweight. The disagreement is timing, and right now timing wins.
- **Energy.** Cecil holds MPC, EOG and SLB; Marky is stopped; Ophelia is defensive, "no new size," with a premium that "can come back as fast as it left."

**The single biggest risk: a Fed tightening into a credit-led slowdown.** The pieces are on four pages at once: dots at 4.6% (calendar), HY–IG 279 and widening ahead of stocks (Canary), banks under their 200-days on a flatter curve with CMBS and private-credit headlines (financials), and AI build-outs pausing for financing (industrials). If **PPI is hot Tuesday** and January hike odds rise while **retail sales miss Wednesday**, the Council gets both halves of the mistake in one week. Watch HY–IG 300 and S&P breadth under 40%.

**The single biggest opportunity: duration-hedged quality at reset prices, once the tape stops.** Inflation is cooling (core +0.2%, expectations 3.5%, ULC -2.0%); if the Fed's dots are wrong, the 10-year has room under 4.75%, and the names the desks already want are 15–30% cheaper than a month ago: AVGO at 11.4x forward with revenue nearly doubling, Lilly at 27x after a pill approval, regulated utilities at 14–17x, Prologis 22% under target, Comcast at 7.5x and 5.0%. The trigger is not a price; it is a quiet week (VIX under 22 for five closes) with credit stabilizing.

**Cash posture.** Raise, don't deploy. The Council's own book took three CORE stops on Thursday (section 5) and comes into the week with **52.5%** of its money freed by the stops (ALL 21.0, TGT 18.7, TROW 12.8) on top of the 15% cash it started with: about two-thirds in cash unless Monday's scan redeploys it.

---

## 5. MONDAY WATCHLIST

*All fifteen wikis fresh. Levels are Friday Dec 11 closes from the sector pages; macro from facts.json. Arena: week of Dec 14 is open on #256.*

**Macro gates (these outrank every ticker line):**

| Gate | Level now | Trigger | Action |
|---|---|---|---|
| **Credit, Mon** | HY OAS **376**, HY–IG **279**, CCC 1,381 (Thu 12/10) | Friday's print: HY–IG **over 300** / back under 250 | Over 300 is Cecil's next line and sets up Canary's red (>350); under 250 clears the strict criterion |
| **Musalem + 3M bill, Mon** | 3M **4.245%** (auction prior 4.255%) | Musalem endorses January; bill **over 4.30%** | Back-to-back hikes priced; 2Y over 4.85% |
| **Oracle, Mon AMC** | $97.18; whisper $1.97 vs $1.89; straddle **±15.0%**, put-heavy | Funding miss / funded backlog | Miss: AI-debt worry spreads, VIX over 26 (calendar); SMH under $413.06 |
| **PPI + Empire, Tue** | cons PPI -0.1%, core **+0.2%**; Empire 10.3 | Core **> +0.3%**; Empire **< 0** | Hot: January odds up, 10Y back over 4.95%. Empire negative: manufacturing joins GDPNow |
| **Retail sales + IP + NAHB, Wed** | cons **0.0%** (ex autos -0.1%); IP +0.1%; NAHB 25 | Retail **< -0.1%**; control **> +0.5%**; NAHB **< 23**; IP **< -0.5%** | Retail flag raises / consumer firm (GDPNow back over 2%) / housing-industry flags |
| **Starts, claims, Philly; MU + NKE, Thu** | Starts cons 1.255M; claims 190K; MU whisper $39.86 (±11.5%); NKE whisper $0.39 (±7.7%) | Starts **< 1.20M**; claims **> 215K** | Housing flag raises / layoffs join the growth scare. MU decides "peak or middle" for memory |
| **UMich final, Fri** | 55.7; 1-yr 3.5% | 1-yr **≥ 3.8%** | Expectations turning up support a January hike |
| **VIX** | **23.25**; VIX/VIX3M 0.960 | Close **over 26** / a week under 22 | Over 26 = Thursday again; a week under 22 clears the flag and is the first condition to add |
| **Breadth** | S&P **40.4%** over the 50-day | Under **40%** / back over **50%** | Red (Canary) / Marky's add condition |
| **SPY** | **$705.29**; 200-day **$735.34** | Close over $735.34 | The calendar deploys over the 200-day, not under it |
| **DXY** | **105.51**; 52W closing high 105.67 | Close **over 106** | Materials restriction holds until a weekly close under 99 |
| **10-year** | **4.883%** | Weekly close **over 5.00%** / **under 4.75%** | Re-raises the rates flag / the growth-scare line |

**Sector funds (Marky's rules, from each page):**

| Fund | Close | Position | Add / Entry | Stop / Warning |
|---|---|---|---|---|
| XLK | $156.07 | Flat | Close over **$160.69** on a strong close with volume over 15.5M → a third | New third's stop under $148.09; under $153.46 watch $148 |
| SMH | $427.03 | Flat (stopped Mon) | Close over **$440.79** on volume over the 20-day → a third | Stop under **$413.06**; under it, $393.88–400.06 |
| XLC | $110.98 | Long full, avg $110.52 | Weekly close over **$112.21** makes the 200-day support | **$104.85**; two closes under the 50-day → tighten to the 20-day |
| XLF | $54.31 | Core only | Full-session close over **$56.19** in the top half | Close under the **200-day $54.06** ends the core |
| XLI | $163.53 | One third from $162.47 | Two closes over **$167.17** | **$155.81**; a second heavy close under $162 = reconsider |
| XLB | $49.86 | Flat (stopped Thu) | Close over **$50.86** (restriction on new commodity longs stays) | Under $48.34, the November low |
| XLE | $58.82 | Flat (stopped Fri) | Close back over **$59.82** this week → half | Half's stop under $58.75 |
| XLV | $179.46 | Flat (stopped Thu) | Two closes over **$180.42** → half; $185.36 → the rest | Half's stop under **$177.07** |
| XLU | $41.81 | Flat (stopped Fri) | Close over **$42.87** on volume → starter; $43.82 full | Starter's stop under $41.78; $39.25 below |
| XLP | $89.28 | Half from $81.70 | Close over **$92.68** rebuys the half | Close under **$88.92** (36 cents) |
| XLRE | $43.57 | Long from $43.46; Ophelia normal size | — | Close under **$43.16**; defensive under $42.13 or 10Y over 5.30% |
| XLY | $115.27 | Flat (stopped Thu) | A second straight close over **$115.16** | Under $112.46 |

**Names with dated triggers or lines:**

| Ticker | Close | Event / Line | Read |
|---|---|---|---|
| **ORCL** | $97.18 | Mon Dec 14 AMC | 40.9% drift since its last print; open interest flipped 3:1 to puts; "the AI-debt weak link" |
| **MU** | $756.75 | Thu Dec 17 AMC; est $38.29–38.32 | +4.1% into the print at 10.2x trailing; YMTC fab reports and Qualcomm's handset warning against TrendForce's +15–20% DRAM pricing |
| **NKE** | $34.16 | Thu Dec 17 AMC; est $0.36–0.39 | Beat 8/8; NKE is ~1% of XLY |
| **GIS** | $31.54 | Thu Dec 17 BMO; ±5.4% | Cecil's hardest study: 10.1x, 7.7% yield |
| **NVDA** | $127.53 | 52W intraday low **$123.88** | Thursday closed 4 cents over the 52-week closing low; 36% under its 200-day |
| **AVGO** | $350.80 | — | Over its 50-day, 4.4% under its 200-day; Cecil won't chase a 9% day |
| **GOOGL** | $268.85 | 52W closing low **$265.09** | A break is XLC's bear case (19% of the fund) |
| **CMCSA** | $26.38 | Starter near **$25.54** | Cecil, not on the upgrade day |
| **XOM** | $152.54 | 200-day **$155.84** | Cecil's first energy buy, not under the 200-day |
| **SLB** | $44.11 | — | Cecil -15.9% from $52.44: "Monday's session decides it" |
| **KRE** | $62.54 | 50-day $70.14 | RSI 19.7; Ophelia's neutral condition is KRE back over its 50-day with 2s10s over +25bp |
| **HYG** | $76.12 | 52W closing low $75.95 (Thu) | A new low with Treasuries rallying is the credit split |

**The Council book (week of Dec 7, provisional; the tracker scores it Monday).** From Monday's opens, by a fresh Yahoo pull of the five names (not the tracker's numbers): **BIIB +0.3%** ($300.99 → $301.84), **REGN +2.1%** ($1,019.91 → $1,041.10). **Three CORE stops fired Thursday Dec 10:** **ALL** traded to $259.12 through its **$260.97** stop and closed $260.53 (Friday $251.04); **TROW** traded to $97.37 through **$99.38** (Friday $96.20); **TGT opened $166.00, under its $169.84 stop**, a gap through the level (Friday $164.30). Booked at the stop levels the book is about **-2.3%** (about **-2.7%** if TGT is booked at its $166.00 open), against **SPY -2.7%** from its $724.86 open; held to Friday's close it would have been about **-4.1%**. `tracker.py --close` decides how the TGT gap is scored. **The fund lines from the Dec 7 report:** XLV closed Thursday and Friday under **$181.30** (the line under BIIB and REGN), XLF closed under **$56.03** (under ALL and TROW) from Thursday, XLP is over **$87.96** (under TGT). The book-level line amendment is still open for the owner, so these are recorded, not acted on.

---

## 6. CROSS-SECTOR CONNECTIONS — The Hidden Wires

**Wire 1 — The AI financing chain.** Dots to **4.6%** for 2027 (calendar) → higher cost on the debt funding data centers → Nscale pauses its Monarch AI data center, Wells Fargo flags its financing, Barclays the backlog hit; Blue Owl shelves a $25B data-center sale (industrials, financials) → **CAT -9.6%** (led the Dow's 1,613-point drop), **GEV -12.8%**, **ETN -6.5%**, PRIM -6.8% Thursday (industrials) → **CEG -8.9% to a 52-week closing low**, VST giving back its midweek run (utilities) → **DLR -4.0%, EQIX -2.8%**, both under all three averages (real estate) → **NVDA -8.1%** on a rental model, **CRWV -15.0%**, ORCL at a two-year low (semis, tech) → TD's "AI credit bust" call and HYG's 52-week low (Canary). The counter-current runs on the same wire: **AVGO +10.6%** ("no standalone neocloud deals unless its top five customers stand behind the demand"), **META +9.9%**, TSMC +63.5% Y/Y revenue. One rate decision repriced the whole build-out by who signs the check.

**Wire 2 — The rate chain that broke the havens.** 10-year **-13.9bp** after a hike → Treasuries become the shelter: TLT +1.58%, LQD +0.53% (Canary) → BofA's Hartnett names "crowded quality havens" exposed to a bond rotation, Lilly and Walmart tagged (healthcare, staples) → **XLU -5.85%**, its worst week in two years of bars, with all 23 names down; **XLP -3.61%**, 19 of 20 down; **XLV -3.19%** → yet mortgages *rose* (Freddie 30-year **7.23%**, MBA **7.35%**) → existing home sales **3.49M** → **Toll Brothers -15.4% miss, -5.5%** (earnings alert #268), LEN Wed and KBH Dec 22 next → the curve flattens (2s10s +14 par) → **KRE -6.34%**, money-center banks under their 200-days (financials). Real estate is the one place the chain helped: XLRE -1.78%, back to normal size.

**Wire 3 — The geopolitical energy loop.** Reported Iran de-escalation (House vote, Israeli leadership change; secondary outlets) plus EIA builds (crude +2.36M, distillates +5.89M) → **WTI -7.2% to $77.20**, February Brent about -7.5% → **XLE -6.50% under its 200-day**, all thirteen large caps down, diesel crack ~$58 from ~$88 four weeks ago (energy) → Friday: Reuters ties tech's rebound to the oil drop; SMH +3.3%, XLK +1.2% (tech, semis) → transports' fuel bills fall but UPS, CSX and two others are downgraded on labor and comparisons anyway (industrials) → gasoline drives November's -0.1% headline CPI and breakevens to 2.09% (calendar, Canary) → natural gas goes the other way, **+11%**: feedstock cost for **Dow (-13.0%)** and the gas-heavy utilities, while Comstock, a Haynesville producer, fell 16.3% (materials, utilities, energy).

**Wire 4 — The dollar export wire.** Fed hike → **DXY 105.67** Thursday, a 52-week closing high; euro and sterling at one-year lows (Canary turns DXY red) → materials' restriction on new commodity longs stays ON and "for once it paid": STLD -10.3%, NUE -8.3%, CLF -12.4%, DOW -13.0% (materials) → staples' overseas-sales headwind for PG, KO, PM, MDLZ → healthcare over its 102 translation line → copper 0.11 from its 52-week low, gold -1.0% → Canary: a slowdown "exported." The dollar is the only asset on the Grid that kept rising all week.

**Wire 5 — The consumer stress triangle.** Payrolls **-6K** (Dec 4), consumer credit **+$6.15B** vs $14B, NFIB miss, Redbook slowing to 9.6% Y/Y (calendar) → **Tesla -15%** on the end of the SpaceX talks, **Lululemon's** third guide cut and footwear exit, **Ross -7%** on no news for a second week (discretionary) → **Target -7.1%** on Goldman's Sell, **Costco -5.1%** as membership-fee growth slows, **Campbell's** snacks profit -60% (staples) → MarketWatch: "bank stocks flashing a warning about consumers," while Wells Fargo's CEO calls consumer finances "quite strong" (financials) → against it: UMich **55.7** from 51.5, gasoline falling, food at home **+0.6%** (discretionary, staples). Retail sales Wednesday sits 0.1 point above the flag line.

**Wire 6 — The cable-for-wireless swap.** AT&T warns fiber revenue per customer falls again (Tue) and Wolfe upgrades Comcast → **CMCSA +8.5%, CHTR +11.5%** that day, Charter's biggest day in two years (comm services; discretionary tracks Comcast too) → Comcast's CFO cites record wireless line adds → **T-Mobile -5.9%** to its lowest close since Nov 4, Verizon -1.1%, AT&T -1.6% → XLC +2.73%, the only sector up. The week's one green fund was a share shift inside telecom plus Meta, not a macro bid.

---

## 7. SECTOR CONTRADICTIONS — Where the Wikis Disagree

### A. Truth Layer — facts.json against the sector pages

facts.json wins on every row; the sector pages' numbers are recorded here, not restated elsewhere.

| Item | facts.json | Sector-page variant | Why they differ |
|---|---|---|---|
| 2-year | **4.78%** (Thu 12/10, FRED DGS2) | 4.74% Fri (Treasury par: tech, financials; also market_state) | Day and source; Friday's FRED print not yet posted |
| 10Y–2Y | **+10** (mixed-day) | +14 (Grid A par, market_state); +15 (Canary, same-day Thu) | Friday 10Y paired with Thursday 2Y |
| 3-month | **4.245%** (^IRX, discount basis) | 4.37% (tech par), 4.36% Thu (DGS3MO, Canary) | ~12bp basis gap |
| 10Y–3M | **+64** | +51 (tech, financials; par) | Same basis gap |
| DXY | **105.51** | 105.49 Fri evening (all Grid A and Grid B pages) | Evening read vs close; Grid C and the calendar carry 105.51 |
| WTI | **$77.20** (CLF27 settle), **-7.2%** | **$76.95** Fri evening, "about -$6.20, -7.5%" (energy, tech, financials, industrials, discretionary) | Evening read vs settlement; energy flags its own number "provisional until Saturday's settlement load" |
| Brent | — (not in facts.json) | $82.74 (tech, financials: BZ=F, the **March** contract) vs $84.49 (energy: February, Fri evening) vs **$84.77** (semis, calendar: February, Dec 11 bar) | Contract month; energy warns BZ=F's -9.7% mixes two months |
| Gold | **$3,720.60** (GCZ26), **-1.0%** | $3,753.40 (tech, GC=F); ~$3,744 (materials, semis, calendar); materials' "-0.3%" | December gold is in delivery; continuous symbols read a later month |
| Copper | **$5.389** (HG=F), **-3.39%** | $5.49 (tech, industrials), $5.46 (materials), "about -2.0%" | Friday-evening reads; materials flags a tenfold continuous-symbol volume jump again |
| HY OAS | **376** (Thu, Canary) | "not re-sourced, FRED timed out" (tech, financials, industrials, healthcare) | Grid A ran before Canary's second-path fetch |
| Fed path | dot 2027 **4.6%** | "two more hikes in 2027" (comm services, utilities, energy via Central Banking) | Same projection, worded as hikes; not a different number |

### B. Same factor, opposite reads

1. **The 10-year down 14bp after a hike: relief or warning?** Real estate: "the one rate environment this sector can live in," back to normal size. Calendar: duration add finished. Utilities: "not a rate trade ... sold as an equity," worst week in two years. Financials: a bull flattener, "both ends moved against them," cautious. Tech: "a growth signal, not a relief signal." Healthcare and staples: Treasuries took the haven flows. **Same factor, one sector up a size, four sectors cut.**
2. **Credit: improving or cracking?** Real estate: Trepp November CMBS delinquency **fell 14bp to 7.73%**, office -46bp, "credit got better on average." Financials: a CMBS class took a **100% loss**, Blue Owl shelved a sale, Chanos short private equity. Canary: HY OAS +28bp, HY–IG at its widest of the run, HYG at a 52-week low. Multifamily delinquency rose a third month (real estate), so the averages hide the tail.
3. **AI demand.** Semis: "Demand is fine; the question is who can fund it at 4.25%," TSMC +63.5% Y/Y, DRAM contracts +15–20%. Industrials: "the doubt moved from chips to the equipment that powers the build-out." Utilities: CEG at a 52-week closing low. Real estate: no leasing announcement, data centers the weakest group. Comm services: Meta +9.9%, Alphabet -5.7%, "the platforms split."
4. **The consumer.** Calendar: soft data on every line. Discretionary: "the consumer is softening and the cost of credit is going up," but UMich rose 4 points. Financials: banks warning vs Wells Fargo's CEO "quite strong." Earnings: 11 of 13 $10B+ reporters beat.
5. **Falling oil.** Energy: supply building, demand headwind from a hiking Fed, defensive. Tech and semis: oil's drop powered Friday's bounce. Industrials and staples: good for fuel and freight costs. Materials and utilities: natural gas *up* 11% is the cost that matters to them.
6. **Healthcare as a shelter.** Healthcare: "the sector lost its shelter role ... the shelter of choice became Treasuries." Canary: XLV correlation fell to 0.300, "falling because they lost money in their own way, not because they protected anyone." Earnings-wise it had the best fundamental week on the Grid (Lilly's trial, pill approval, buyback; two acquisitions).

### C. Counts, bases and dates the pages differ on

- **Sector moving averages, Canary vs sector pages.** XLRE: Canary "a cent under its 200D" vs real estate's 200-day **$43.16**, 41 cents *under* price. XLC: Canary "54 cents under its 200D" vs comm services' **$111.11**, 13 cents over price. XLF: Canary 200-day "$54.29, on it by 2 cents" vs financials' **$54.06**, 25 cents under price. Canary's "only one sector (XLP) is over both its 50-day and its 200-day" vs the sector pages, which put **XLP and XLRE** over both. Different MA bases (adjusted vs unadjusted bars or windows). **The sector pages set the stops; the README breadth table uses them.**
- **SPY 200-day:** $735.34 (Canary, calendar) vs $733.24 (discretionary).
- **NVIDIA:** 52-week closing low "24 cents over" (tech) vs "4 cents over, $125.53" (semis); 200-day $199.70 (tech) vs $200.23 (semis); 7.7x forward (tech) vs 13.7x trailing (semis); next report Feb 24 (tech, earnings) vs Feb 17 (semis, Finviz) vs Feb 16 (EW).
- **Broadcom multiple:** 11.4x forward (tech) vs 37.7x trailing (semis).
- **Micron estimate:** $38.29 (tech, semis; Yahoo) vs $38.32 (earnings, Finviz) vs $38.28 (EW non-GAAP).
- **Costco's quarter:** "+14.5% beat" (earnings, yfinance), "$4.93 underlying, in line" (staples), "Missed Expectations" (EW headline). Same print, three verdicts; basis unresolved.
- **Thursday's Dow:** -1,613 points (industrials, MarketWatch) vs -1,587 (utilities, AP).
- **Payroll figure:** -6K read first-hand on the calendar; discretionary and real estate carry "fell (Reuters headline), not read first-hand."
- **Semis vs Grid A on the 10-year source:** ^TNX 4.883% (semis, calendar, Canary) vs Treasury par 4.88% (Grid A). Same number to two decimals.
- **1-year returns:** XLV +19.9% (healthcare, 252 sessions) vs +18.0% (feed); XLK +5.5% vs +9.0%; SMH ~+15.1% vs +21.0%; XLE +31.6% vs +32.1%. The README scorecard uses the feed.

---

## 8. MACRO CALENDAR IMPACT — A Data Week After a Hawkish Fed

**What this week's data did to the posture.** It swapped one problem for another. The two flags the Council most wanted cleared did clear: **the 10-year closed the week under 5.00%** (4.883%) and **core CPI ended its hot streak** (+0.2%). But they cleared for the wrong reason: the 10-year fell because GDPNow halved, not because the Fed signaled a pause, and the Fed answered a benign CPI by raising its 2027 dot by half a point. Fear came back on Thursday (VIX 26.23) and the VIX > 22 flag re-raised. Calendar net: **two flags (VIX > 22, NFP < 150K)**, with three triggers hit: **3Y auction over 4.75%, 2027 dot over 4.1%, existing home sales under 3.6M.** FedWatch had back-to-back December and January hikes at 71% before the meeting (TheStreet); no post-meeting reading was retrieved.

**Next week's gauntlet** (no CPI, NFP, PCE, GDP or FOMC Dec 14–18; November PCE and the Q3 GDP third estimate are expected the week after):
- **Mon Dec 14:** Musalem 8:30 AM (a January endorsement prices back-to-back hikes; 2Y over 4.85%). 3M/6M bills (3M over 4.30% = bills pricing January). G20 opens. **Oracle AMC** (±15.0%, put-heavy): the first tracked test of the AI-debt worry. Friday's credit print posts (HY–IG over 300 is the next line).
- **Tue Dec 15:** **November PPI** (cons -0.1%, core +0.2%; core over +0.3% = pipeline inflation re-accelerating, 10Y back over 4.95%). Empire (cons 10.3; under 0 = contraction). Bowman, Williams. HEI, NDSN after the close.
- **Wed Dec 16:** **Retail sales** (cons 0.0%, ex autos -0.1%; under -0.1% raises the Retail flag; control over +0.5% = consumer firm, GDPNow back over 2%). IP (cons +0.1%; under -0.5% is a flag candidate), NAHB (cons 25; under 23). EIA crude. JBL, LEN (the second builder after Toll).
- **Thu Dec 17:** Housing starts/permits (cons 1.255M / 1.310M; starts under 1.20M with pending sales negative = housing flag), claims (cons 190K; over 215K = layoffs), Philly Fed (cons 11.8), import prices (over +0.5% = the strong dollar not disinflating). ACN, CTAS, **GIS**, FDS before the open; **MU and NKE** after the close.
- **Fri Dec 18:** UMich final (cons 55.7; 1-yr ≥ 3.8% = expectations turning up), LEI (≤ -0.5% = recession-signal pressure). CCL, DRI.
- **Beyond:** WTI January expiry around Dec 18–21; GTE and CRK deal closes by year-end; Virginia rules on NextEra–Dominion by Jan 11; US–China truce expires Jan 10; UNH opens the season Jan 12, banks Jan 14–15; FOMC Jan 27.

**How it hits the Council's posture.** The week is a referee between the hawkish dots and the falling nowcast. **A hot PPI plus a firm retail print** keeps the January hike live, pushes the 10-year back toward 5% and hurts the rate-sensitive funds that are still long (XLRE on its 200-day, XLP 36 cents over its 50-day). **A cool PPI plus a retail miss** confirms the growth scare: good for duration, bad for cyclicals, banks and the AI-capex names already stopped out. **The worst mix is hot PPI with a retail miss**: tightening into weakness, the policy mistake the calendar names. Oracle Monday and Micron Thursday decide whether AI financing doubt widens or narrows on either side of the data.

**The posture into Monday.** Bills first at **4.245%**. Duration: the calendar's add finishes on the weekly close under 5.00%; it now hedges a growth scare. Equities: Marky long only XLC (full), XLRE, half XLP, core XLF, one-third XLI, each on a stop within cents to a few dollars; seven funds flat with written re-entry lines. No new size until VIX spends a week under 22 and S&P breadth recovers over 50%. AI-capex underweight, sorted by customer credit. Materials restricted while DXY sits over 101. Energy defensive. The Council's own book comes in with three of five names stopped on Thursday and BIIB and REGN still held: the cash question for Monday's scan is whether to redeploy into a tape the three desks agree is not ready.

---

*Last updated by Saturday Research Crew: 2026-12-13 (Synthesis Agent, single-agent sequential run, LATE: scheduled Saturday 2026-12-12 20:26 ET, run Sunday ~22:27 ET after a session interruption; STEP 0a input guard passed 5 of 5 at first look, no wait; all market data as of Fri 2026-12-11 closes)*
*Next update: Every Saturday 8:26 PM ET*
*Data sources: macro/facts.json (canonical macro, generated 2026-12-13), data/market_state.json (as_of 2026-12-11), the fifteen wikis in wiki/, a Yahoo pull of the Council book's five names and SPY (Dec 7–11 daily bars) for the provisional mark; Council book entries and stops from the 2026-12-07 cron.log booking line*
