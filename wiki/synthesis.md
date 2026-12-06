# Weekly Council Synthesis — Week Ending Friday, December 4, 2026

> ✅ **DATA FRESHNESS (STEP 0a INPUT GUARD, then STEP 0, both checked first). ALL FIVE GUARD CHECKS PASSED AT FIRST LOOK; NO WAIT. ALL FIFTEEN WIKIS ARE FRESH AND THE TRUTH LAYER IS CURRENT. THIS JOB RAN ON SCHEDULE (Saturday 2026-12-05, ~20:29 ET).**
>
> - **Input guard.** (1) `data/market_state.json` as_of **2026-12-04**, the week's last session (five full sessions). (2) `macro/facts.json` generated **2026-12-05** (Canary Watch, commit 67cf40a, pushed 19:50 ET). (3) No `stale: true` on WTI or gold: both are the feed's Dec 4 contract settlements (CLF27, GCZ26). (4) All fifteen wikis stamped on or after Dec 4. (5) `logs/cron.log` shows a START and an END for Grids A, B and C (Friday night), the feed builder (09:25–09:40), Semis + Economic Calendar (18:39–18:47), Earnings Surveillance (19:16–19:52) and Canary Watch (19:49–19:54); nothing was in flight. `truth_check --staleness` on a copy of the tree: 16 ok, 1 warn (`universe.md` carries no stamp; it is not one of the fifteen), 0 fail.
> - **Fresh, stamped 2026-12-04 (Friday-night runs, Friday bars):** tech, financials, healthcare, industrials (Grid A); consumer-discretionary, consumer-staples, materials, real-estate (Grid B); utilities, energy, communication-services (Grid C). **Fresh, stamped 2026-12-05:** semiconductors, economic-calendar, earnings-surveillance, canary-watch. **No wiki is over the 7-day line. No stale page.**
> - **Every macro number below equals facts.json:** 10Y **5.022%**, 5Y **4.859%**, 2Y **4.86%**, 3M **4.218%**, 10Y–2Y **+16**, 10Y–3M **+80**, VIX **21.67**, SPY **$728.08**, DXY **104.90**, EUR/USD 1.0813, USD/JPY 160.935, WTI **$83.15** (CLF27), gold **$3,756.40** (GCZ26), copper **$5.578**, BTC **$45,358**, HYG **$76.35**, LQD **$103.24**, fed funds **3.75–4.00%**, stance **Hike**. All twelve sector ETF closes and week changes on the sector pages match facts.json to the cent.
> - **Fields to read twice.** The **2Y (4.86%) is FRED's Thursday Dec 3 print**, so the **10Y–2Y of +16** pairs Friday's 10-year with Thursday's 2-year; same-day Thursday is **+22** (Grid A's Treasury par curve agrees: 2Y 4.86%, 10Y 5.08%, +22). facts.json's 2-year moved **+25** against Wednesday Nov 25; like for like against Friday Nov 27 (4.69%) it is **+17**, the figure Grid A prints. **Credit rows are Thursday's** (HY OAS **348**, HY–IG **255**); Friday's payrolls-day print posts Monday. **Gold** is three numbers on the Grid: facts.json's December settlement $3,756.40 (+3.2% on the feed), materials' and tech's Friday-evening continuous read ~$3,820 (+5.0%), and the calendar's ~$3,783 (+3.95%). December gold is in its delivery month; the feed's Finviz cross-check put @GC 1.7% over the feed. Section 7 carries all three.

---

## 1. CECIL'S SYNTHESIS — Fundamentalist Lens

**The week's valuation story is one word: auditable.** NVIDIA delayed its fiscal Q3 10-Q and acknowledged material weaknesses in internal control over financial reporting (WSJ, Reuters, Axios headlines; issue #250). Its multiple did not get cheaper so much as unreadable: **14.9x trailing** on the semis page, **8.4x forward** on the tech page, both on numbers "the company's own controls haven't signed off." Semis' Cecil: *"Fifteen times earnings isn't cheap when the earnings haven't cleared the auditors."* Tech's: *"I don't buy a company I can't read at any multiple."* The same week, **Marvell** beat by a whisker, guided Q4 to $3.9B and rose **8.1%**; **Salesforce** beat by **20%**, guided below and fell **4.9%** (the earnings page: 24 of 30 $10B+ reporters beat, average day **+0.8%**, and "the guide set the price"). **The market paid for clean numbers and a guide that bends up, and discounted anything it could not audit.**

**Value against traps, across the Grid.**
- **Cheap and on the list:** **Comcast at 6.9x and 5.3%** after five straight lower closes with no news ("the name I would buy first; I want one week that does not make a lower close"). **Exxon at 13.0x**, 14% to target, first on the energy list now that OPEC+ deferred to June, but "not above the 50-day ($168.14)." **ETN at 20.8x**, still first on industrials and still not started: "Friday showed it still trades with the AI names." **Sysco at 15.4x**, 9% under target. **BAC at 9.0x** and **C at 8.9x**, both waiting (BAC on a clean Jan 15 quarter, Citi on a regulator). **JPM at 12.4x** moves from "unread" to "on the list, waiting for the curve." **TXN**, the one top-ten chip 4.9% over its 200-day. **SRE at 14.8x**, over its 50-day. **CCI at 5.1%** on study.
- **Cheap and trapped:** **MU at 9.8x trailing / 3.6x forward** after a Goldman upgrade, with TrendForce dating the DRAM peak to late 2027 ("priced for that peak already," semis; "a cycle trap," tech). **NUE 11.5x, STLD 9.8x**: "still what I want, and the rule still says no" (DXY restriction). **GIS at 10.7x with a 7.3% yield**: "a dividend that big says the market doubts the payout"; Dec 17 first. **Ross at 22.8x, 29% under target** after a held guide; the holiday number first. **MPC at 6.6x** while the diesel crack fell about $9 to ~$62: "the stocks are ahead of the margin."
- **Priced, not chased:** **PANW at 94.8x forward**, 11% over its target after +27.2%. **REGN at 14.1x** and **AMGN at 19.3x**, both at records and over their targets ("REGN ran without me; I don't chase"). **ADP** at a record, 4.7% over target ("a payroll processor, not a factory"). **Costco at 44x** into Thursday's print. **Walmart at 39x** after -4.8%. **Welltower at ~85x**, "a momentum name now." **ED** 7% over target. **Disney** 1% from target.

**Dividend-yield spreads that matter.** The 10-year at **5.022%** and the 3-month bill at **4.218%** set the bar, and almost nothing clears it. **XLU 2.78% → -224bp** (from -215), **XLP 2.41% → -261bp** (from -248), **XLRE 3.30% → -172bp** (from -160): all three shelters got more expensive to hold in carry terms in the same week money moved into them. The yields that compete: **Verizon 6.0% (~+95bp over the 10-year)**, **Altria 5.8%**, **Realty Income 5.5%**, **Comcast 5.3%**, **Avista 5.0%**, **GIS 7.3%** (with the payout doubt). Bills still beat every sector ETF yield on the Grid.

**His book, marked by the pages.** Up: **GE +17.9%**, **VZ +16.3%**, **TMUS +14.8%**, **LMT third +10.6%**, **DTE +7.7%**, **O 7.4% in the money**, **PPG 17% over basis**, **CVS third +2.6%**. Down: **NFLX half -18.5%** (now out of XLC's top ten), **VST -15.1%** (recovering from -19.3%; the $112.89 line held), **LRCX third -14.6%**, **UNH -11.0%**, **SLB -7.6%** ("the name I watch for a stop"), **ELV -7.4%**, **AXP -2.3% on the week** (3.5% under its 200-day add line), **EOG -0.4%**. MSFT add held at 18.6x ("I do not add again into a report that OpenAI, its largest AI partner, trails its revenue plan"). **He adds to nothing this week**, and the reason is the same on six pages: the Fed, CPI and NVIDIA's filing all land Wednesday–Thursday.

---

## 2. MARKY'S SYNTHESIS — Technician Lens

**Four days up, one day down, same place.** SPY closed **$728.08**, -0.03% on the week, after four sessions to $739 and **-1.50% Friday**. The Friday break was narrow: **XLK -3.76%, SMH -6.05%**, while XLV (+1.57%), XLP (+1.0%), XLRE (+1.1%) and XLB (+0.7%) rose the same session. Canary: *"The index went nowhere and the stocks inside it went up"*: **RSP +0.64% vs SPY -0.03%**, **64.0%** of S&P members over their 50-day, **60.0%** over the 200-day, **28 new highs** on payrolls day. SPY itself is **0.9% under its 200-day ($734.65)** and 3.4% under its 50-day ($753.89).

**The Grid's positions: eleven of twelve long, at mixed size.** New this week: **XLC starter** at $109.26 (Monday, over the 50-day; stop $104.85), **XLI second third** at $170.02 (Tuesday, 50-day retaken), **XLE second half** at $63.09 (Tuesday; full, average $62.38), **XLU starter** at $44.50 (Wednesday, first close over the 200-day since Nov 16). Whipsaws: **XLV's re-added half** came off at Tuesday's $180.79 and went back on at Thursday's $182.52; **XLP's second half** was stopped at $90.52 Tuesday, and Friday closed six cents under the $92.68 rebuy line. **XLK stays flat**: four closes over $160.69, none on volume over the 15.9M 20-day, and Friday's low ($160.15) was last Friday's close to the cent. **SMH: long half from $460.18**, Thursday closed **18 cents under the add** ($469.35), Friday took 6%; position -4.2%, stop $418.41 untouched.

**Levels that matter.**
- **The 200-days that held or broke:** XLI closed Thursday **15 cents under its 200-day ($172.43)**, then turned away at Friday's open, a twelfth Friday under. XLC tagged its **200-day ($111.22)** intraday Wednesday and was sold. XLU took its **200-day ($43.89)**. XLK is **6.5% under its own ($171.99)**; SMH **19.6% under ($526.97)**.
- **A death cross:** SMH's **50-day ($524.77) crossed under its 200-day** this week, both ~19% overhead, and the fund was **sold in the $460–474 band for a third week**.
- **Shelf tests that held:** XLF tested its **50-day ($56.03) to the cent** Thursday and held twice; XLRE's low close was 44 cents over its 200-day; XLB's Wednesday low close was 66 cents over its 200-day.
- **Near the highs:** XLP six cents under its $92.68 52-week closing high; XLV two cents over its lost $185.36 line; XLB $1.31 under its $53.90 high; XLY $2.34 under $123.75.

**Volume did not confirm.** XLK, XLI, SMH and XLE traded **under their 20-day volume every session**. Friday was the heaviest day for XLI and the second-heaviest for XLK, both down days. Rallies on light volume and selling on heavier volume is a correction tape, not a trend.

**Correlations breaking.**
1. **Utilities rose with yields.** XLU +1.55% while the 10-year rose 8.6bp: "a defensive bid, not a rate trade." Its SPY correlation rose to 0.680 from 0.591.
2. **Staples decoupled:** XLP's 30-day correlation with SPY fell to **0.074**, the one to watch for a flip negative.
3. **Energy rejoined:** XLE went from **0.113 to 0.397** as the Gulf story left the tape; WTI was flat and refiners rose 4–8% against a crack that fell ~$9.
4. **XLK 0.964 and XLI 0.963**: tech and industrials are one trade, which is why GE Vernova (-6.7%) and Eaton (-3.7%) fell with the chips on Friday.
5. **Gold rose with the dollar at a 52-week high**, and **Bitcoin fell 24% while high yield tightened 29bp**: two pairs that usually move the other way.

**Volatility:** VIX closed **under 20 three times** (19.26, 18.38, 18.46), the first since Nov 13, then **21.67** Friday; VIX/VIX3M **0.961**, contango every session; VVIX jumped 13 points Friday to 101.44. Canary's Marky: *"A reflex, not a regime ... the weakest yellow since this started."*

---

## 3. OPHELIA'S SYNTHESIS — Macro Lens

**The rotation story: a flat index hid a rotation.** Week: **XLI +3.07%**, **XLE +2.01%**, **XLU +1.55%**, **XLB +0.84%**, **XLV +0.64%**, **XLC +0.51%**, **XLRE +0.50%**, **XLK +0.41%**, **SMH +0.17%**, **XLY -0.02%**, **XLP -0.06%**, **XLF -1.24%**. Two rotations ran at once. Through Thursday, money went into industrials on the data (Chicago PMI 57.4, ISM 55.4 and 55.8) and into Alphabet, memory and cybersecurity. On Friday, money left the AI-capex complex (NVIDIA's 10-Q, a WSJ report that OpenAI missed its targets) and went to the shelters. **Financials were the only real loser**: KRE **-5.09%** to its lowest close since May, on a front end that rose 17bp (same-day basis) and a Morgan Stanley downgrade of the banks.

**The macro cross-currents.**
- **Rates up, on real yields.** 10Y **5.022%** (+8.6bp), back over 5.00% on Tuesday's risk-on day and held there through a -6K payroll print (only -5.4bp on the day). 5Y **4.859%** (+11.3bp), 3M **4.218%**, a 52-week closing high. The 10Y breakeven fell to 2.11%, so the **real 10-year rose to ~2.91%**: not inflation fear, tighter money.
- **The dollar at a one-year high.** DXY **104.90**, with **105.04 Thursday a 52-week closing high**; USD/JPY **160.935**, over 160 from Wednesday. Materials' commodity-long restriction stays ON; staples flag the overseas-sales headwind.
- **Growth: the surveys and payrolls disagree.** Chicago 57.4, ISM manufacturing 55.4 (prices **70.2** from 75.2), ISM services 55.8 (new orders 61.9; prices **68.5** from 73.0), JOLTS 7.74M, claims 181K, GDPNow 3.1%, UMich 55.7. Then **payrolls -6K** against +90K, October revised to +144K, while **unemployment fell to 4.0%**. Soft details at the edges: Challenger cuts +71%, services employment 48.9, quits down. The calendar's Ophelia: *"I take the payroll flag seriously and the payroll number skeptically."*
- **Inflation cooled at the margin** for the first time since October: both ISM price indexes down 4–5 points, AHE +0.2%, UMich 1-year expectations 3.5% from 3.7%.
- **Credit calmer, crypto not.** HY OAS **348** (-29bp), IG 93, CCC 1,350, HY–IG **255** (thirteenth print over 250, five from clearing). **Bitcoin -24.23% to $45,358**, a new low on Canary's fetch, around the Thursday encryption warning. Canary: *"Either a crypto-specific event or the first sign of a deleveraging that has not reached credit yet."*
- **Oil quiet.** OPEC+ held Q1 targets and deferred baselines to June 6; Iraq rejected its audit. **WTI $83.15**, flat on the same contract; Brent February +0.9%. Saudi Arabia cut January prices to Asia. Houthi claims continue under #238.
- **China soft:** official manufacturing PMI **49.4**, a second month under 50, no stimulus.

**Contradictions she flags.** The bond market priced a hike that the jobs report argued against; the shelters rallied on a week their carry got worse; the factory economy is "fine" (industrials) while store traffic, diesel demand and payrolls say otherwise (discretionary, energy, calendar).

**What the Economic Calendar revealed.** Three regime flags, up from two: **10Y > 5.00% re-raised**, **NFP < 150K raised** (first negative print on the page), **CPI MoM > 0.3% carried**; **VIX > 22 cleared** (under 22 all five closes). *"Fear left this week ... Two things came in its place. The ten-year went back over five, and payrolls printed minus six thousand."* The FOMC is priced for **+25bp to 4.00–4.25%** on Dec 9 (pre-payrolls FedWatch 91.5% / 8.5% for 50bp; ~87.5% reported after), CPI follows the next morning. Her posture: **bills first; keep the duration third, add nothing before CPI; no new gross equity exposure into the Fed; AI-capex underweight until NVIDIA files.**

---

## 4. CONSENSUS SYNTHESIS

**Where all three agree.**
1. **Nothing new into Wednesday–Thursday.** Every desk with a pending add holds it: SMH ("nothing new into Wednesday"), XLK flat, XLF's second add, XLI's last third, XLRE back to half size, the calendar's duration and equity exposure, Cecil's whole list. Three dated binaries land in 18 hours: **the NVIDIA 10-Q extension (by Dec 9 by rule), the FOMC and Broadcom (Dec 9), CPI (Dec 10)**.
2. **The AI trade now has an audit question and a customer question.** Tech: "who pays for the build-out." Semis: "the demand question is now about one customer's revenue, not about chips." Earnings: "the filing, not the earnings number, is now the open item." Calendar: "AI-capex names underweight until NVIDIA files its 10-Q." Industrials and utilities: the power names still trade as AI beta.
3. **The shelter worked, and it isn't free.** XLV, XLP, XLU and XLRE all rose on Friday's -1.5% day; all four pages warn the money is "fickle" and the carry gaps widened.
4. **Bills first.** 3M **4.218%**, a 52-week high, with a hike priced.

**Where they disagree.**
- **What payrolls mean.** Calendar and Canary: one establishment-survey print against everything else. Discretionary: "the first soft one I've seen since the confidence spike." Industrials: the ISM "outranks" it. The bond market sided with the surveys.
- **The 10-year back over 5%.** Real estate goes back to half size and the calendar stops duration; utilities and healthcare say their sectors rose through it; financials says the front end is where it hurts.
- **Is credit clear?** Tech's Ophelia wants HY under **340** (8bp away); Canary's Cecil wants HY–IG under **250** (5bp away); financials calls 348 "better than I feared."
- **Size.** Marky's sector rules are long eleven of twelve; Canary's Marky adds size only on a VIX close under 20 that holds or SPY back over its 200-day; the calendar keeps gross exposure flat under the 200-day.

**The single biggest risk: the Wednesday–Thursday stack hits the shelters and the AI complex together.** A **25bp hike with a 2027 median dot over 4.1%**, followed by **core CPI over +0.3%** (a fourth hot print), takes the 10-year through **5.10%**. That is the one outcome with no hiding place on this Grid: the defensives that carried Friday are the rate-sensitive ones (XLU -224bp carry, XLP -261bp, XLRE -172bp), the lenders are already squeezed at the front end, and the same night **Broadcom** reports with a straddle of ±10.8% while NVIDIA's 10-Q is due. If the filing slips past Dec 9 or touches prior periods, the chip complex (SMH stop $418.41) and the power names (XLI's $167.49) go first.

**The single biggest opportunity: CPI clears the flag and the 10-year goes back under 5%.** Inflation inputs already cooled (ISM prices -5, services prices -4.5, AHE +0.2%, UMich 3.5%). **Core ≤ +0.2% on Thursday** plus a Fed that signals a pause after -6K would put the 10-year under 5.00% while breadth is already broad (64% over 50-day, RSP leading) and credit is 5bp from clearing. The Grid is positioned for it with stops close by: XLRE back to normal size, the calendar's duration add finished, XLI's last third over $172.43, XLF's second add over $57.01, and Cecil's list (XOM, ETN, SYY, CMCSA, TXN) with a reason to start.

---

## 5. MONDAY WATCHLIST

*All fifteen wikis fresh. Levels are Friday Dec 4 closes from the sector pages; macro from facts.json. Arena: week of Dec 7 is open on #247 (lock Mon 8:50 AM ET).*

**Macro gates (these outrank every ticker line):**

| Gate | Level now | Trigger | Action |
|---|---|---|---|
| **Credit, Mon** | HY OAS **348**, HY–IG **255**, CCC 1,350 (Thu 12/3) | Friday's print: HY–IG **under 250** / back over 270 | Under 250 clears Canary's credit trigger and the strict criterion; wider on payrolls day says the Bitcoin fall is reaching credit |
| **NY Fed expectations + 3Y auction, Mon** | 1-yr prior **3.9%**; 3Y prior **4.627%** | 1-yr **≥ 4.0%**; 3Y **over 4.75%** | Expectations re-accelerating into the FOMC; the front end pricing more than one hike |
| **10Y auction + trade, Tue** | 10Y **5.022%**; auction prior 5.020%; trade cons -$120B | Stop **over 5.05%**; deficit wider than **-$130B** | A tail holds the 10Y flag through the Fed; a wide deficit drags GDPNow under 2.5% |
| **FOMC, Wed 2:00 PM** | 3.75–4.00%; +25bp priced | **Hold** / **25bp with 2027 dot > 4.1%** / **50bp** | Hold: 10Y under 4.90%, dovish shock. Higher-for-longer dot: 10Y flag stays. 50bp: 10Y over 5.15% |
| **NVDA 10-Q, by Wed (rule)** | $138.81; 10-Q delayed, material weakness | Filed clean / slips or touches prior periods | Clean: semis' first question answered. Slip: SMH toward $418.41 |
| **CPI, Thu 8:30 AM** | cons headline 0.0%, core **+0.2%** | Core **> +0.3%** / **≤ +0.2%** | Hot: fourth straight, 10Y over 5.10%. Cool: CPI flag clears, duration add can finish on a weekly close under 5.00% |
| **VIX** | **21.67**; VIX/VIX3M 0.961 | Close **over 22** / under 20 that holds | Over 22 re-raises the calendar flag; under 20 is Marky's size condition |
| **SPY** | **$728.08**; 200D **$734.65** | Close over $734.65 | The calendar deploys cash over the 200-day, not under it |
| **DXY** | **104.90**; 52W closing high 105.04 | Close **over 105.04** | Canary's red line (>105); materials restriction stays on until a weekly close under 99 |

**Sector funds (Marky's rules, from each page):**

| Fund | Close | Position | Add / Entry | Stop |
|---|---|---|---|---|
| XLK | $160.81 | Flat | Close over $160.69 **and** a strong close on volume over 15.9M → a third | Under $148.09 for the new third; under $160 watch $148 |
| SMH | $440.79 | Long half from $460.18 (-4.2%) | Close over **$473.93** | Close under **$418.41** |
| XLC | $108.03 | Starter from $109.26 | Close over **$111.22** (200-day) | **$104.85** |
| XLF | $56.45 | Core + first add | Full-session close over **$57.01** in the top half of the range | Close under **$56.03** (50-day); then $54.46 |
| XLI | $170.65 | Two-thirds ($162.47, $170.02) | Close over **$172.43** on volume over 8.6M | Under $167.49 takes the second third; under **$155.81** all |
| XLB | $52.59 | Long from $51.21 | — (restriction on new commodity longs) | Close under **$50.90**; overhead $53.90 |
| XLE | $62.91 | Full, avg $62.38 | Close over **$64.40**, then $64.97 | Close under **$59.62**; two failures at the 50-day → half |
| XLV | $185.38 | Full | Two more closes over $185.36 → $189.66 | Under **$181.30** (re-added half); under **$179.10** the rest |
| XLU | $44.41 | Starter from $44.50 | Close over **$44.91** | **$42.82**; under $43.89 is a warning |
| XLP | $92.62 | Half from $81.70 | Close over **$92.68** rebuys the half | Close under **$87.96** |
| XLRE | $44.36 | Long from $43.46 (Ophelia: half size) | Normal size on a Friday close under 5.00% | Close under **$43.12**; defensive under $42.13 or 10Y over 5.30% |
| XLY | $119.95 | Long from $116.93 | VIX under 20 before adding | Close under **$115.15** |

**Names with dated triggers:**

| Ticker | Close | Event | Line |
|---|---|---|---|
| **AVGO** | $317.18 | Wed Dec 9 AMC; whisper $3.89 vs $3.83; straddle ±10.8% | -7.8% Friday into the print; beat 8/8, "it has not been the number that moved the stock" |
| **ADBE** | $218.60 | Wed Dec 9 AMC; whisper $6.36; straddle ±10.2% (wide quote) | 1.6x its norm |
| **COST** | $1,105.04 | Thu Dec 10 AMC; whisper $4.95; ±3.7% | At a 52-week closing high, 44x |
| **LULU** | $102.56 | Tue Dec 8 AMC; ±11.3% | Weak Black Friday traffic; EPS basis $1.01 vs $2.21 unreconciled |
| **ORCL** | $97.52 | Mon Dec 14 AMC; whisper $1.97 (+4.8%); ±16.9% | Two-year closing low; debt headlines |
| **MU** | $727.08 | Thu Dec 17 AMC; ±14.7% | Cecil: cycle trap |
| **NVDA** | $138.81 | 10-Q by Dec 9 (rule) | 31% under its 200-day; no start until filed |
| **CMCSA** | $24.45 | — | Cecil buys after one week without a lower close |
| **XOM** | $162.30 | — | Cecil's first energy buy, not above the 50-day $168.14 |
| **KRE** | $66.77 | — | 5.4% under its 200-day ($70.57); financials' warning if the slide reaches the money-centers |
| **HYG** | $76.35 | — | 11 cents over its 52-week closing low ($76.24) |
| **BTC** | $45,358 | — | Canary's "canary for the canary"; Saturday's bar $43,079 |

**The Council book (week of Nov 30, provisional; the tracker scores it Monday).** From Monday's opens: ALL -1.8%, **ORLY -5.0%**, DUK +0.2%, PGR -3.1%, AAPL -3.7%; about **-2.1%** for the book against **-0.5%** for SPY from its $731.83 open, with ~19.8% cash. **ORLY closed $90.85 on Thursday, under its $91.04 CORE stop** (Friday $91.07, low $90.52); **ALL's Thursday low was $258.65, two cents over its $258.63 stop**. These are a fresh Yahoo pull, not the tracker's numbers; `tracker.py --close` decides how the stop is scored.

---

## 6. CROSS-SECTOR CONNECTIONS — The Hidden Wires

**Wire 1 — The OpenAI receivables chain.** A WSJ report that OpenAI missed its targets (Friday) → the companies owed money by OpenAI fell hardest: **ORCL -9.4%** (two-year low, "worst year since 2001"), **AMD -8.0%**, **CoreWeave -12.2%**, **ARM -10.2%** (semis, tech) → NVIDIA's 10-Q delay the same day → **XLK -3.76%, SMH -6.05%** → the AI-power names in other sectors: **GE Vernova -6.7%, Eaton -3.7%, Primoris -5.4%** (industrials), **Constellation -5.9%** after +10.7% through Thursday (utilities), Alphabet giving back most of Monday's +7.4% (comm services) → while names with clean numbers and other customers held: **MRVL +8.1%**, memory **+8–12%**, **Anthropic** to $1.7T and the Nasdaq-100. The trade is splitting by counterparty, not by sector.

**Wire 2 — The encryption → crypto → gold loop.** Apple, Google and Microsoft joined the NSA in warning that AI threatens current encryption (Thursday) → **PANW +14.2%** that day (+27.2% on the week, into XLK's top ten), **CSCO +7.5%** → Bitcoin fell more than 10% Thursday and **24% on the week to $45,358** (Canary) → materials: "gold and silver rebounded as Bitcoin crashed," Reuters on investors chasing "quantum-safe" assets → **NEM +7.1%**, FCX +6.5% → financials: BLK -1.9% → and credit did not follow (HY -29bp). One security headline reached tech, crypto, metals and an asset manager in two sessions.

**Wire 3 — The front-end squeeze, and the shelters that ignored it.** 2Y **4.86%** (+17bp same-day), 3M **4.218%** a 52-week high, money-market inflows at a 6½-year high (Reuters) → **KRE -5.09%**, BAC -4.0%, PNC -4.4%, SCHW -4.4%, Morgan Stanley's In-Line call on banks (financials) → mortgages stuck at **7.21%**, aggregates CRH -2.1%, VMC -1.0% (materials), HD -0.8% (discretionary) → carry gaps widen (XLU -224bp, XLP -261bp, XLRE -172bp) → **yet XLU, XLV, XLP and XLRE all rose Friday**. The rate chain worked on the lenders and broke on the defensives, because Friday's buyer was hiding from AI, not buying yield.

**Wire 4 — The dollar wire.** DXY **105.04** Thursday (52-week closing high), USD/JPY over 160 → materials' restriction stays on and costs Newmont's and Nucor's 7% → staples: "more overseas-sales headwind for PG, KO, PM and MDLZ" → industrials: "a headwind for exporters" → energy: Saudi Arabia cut January prices to Asia, WTI flat at **$83.15** → healthcare: over its 102 translation line. Gold rose anyway, which is Wire 2 overriding Wire 4.

**Wire 5 — The consumer split triangle.** Cyber Monday a record **$15.6B** (+9.5%), Cyber Week $48.6B (Adobe) → Amazon flat, restaurants and hotels held → but Black Friday store traffic weak → **Ross -8.6%**, Nike -5.9%, Lululemon -5.1%, American Eagle -7.5%, **Walmart -4.8%** (staples) → Kroger's identical sales near zero, EPS on buybacks → payrolls -6K with unemployment 4.0% and UMich up to 55.7 → the diesel crack down ~$9 for a third week (energy) and Dallas Fed 6.8. Clicks up, aisles and trucks down.

**Wire 6 — The refining disconnect.** EIA crude **+3.29M**, a diesel crack from ~$88 to ~$62 in three weeks (energy) → yet **VLO +8.2%, MPC +4.6%, PSX +4.0%** and pipelines TRGP +11.2%, WMB +8.9% → XLE +2.01% with WTI flat → Canary's XLE correlation 0.113 → 0.397. The energy bid is rotation inside a flat market, and the margin it is ignoring is the same demand signal discretionary sees in the stores.

---

## 7. SECTOR CONTRADICTIONS — Where the Wikis Disagree

### A. Truth Layer — facts.json against the sector pages

facts.json wins on every row; the sector pages' numbers are recorded here, not restated elsewhere.

| Item | facts.json | Sector-page variant | Why they differ |
|---|---|---|---|
| 10-year | **5.022%** (Fri, ^TNX) | 5.08% Thu (Treasury par; tech, financials, healthcare, industrials) | Different day and source; the same pages also print 5.02% Friday |
| 2-year, week change | 4.86% (Thu, FRED); **+25bp** vs Wed 11/25 | +17bp (Grid A par, Thu vs Fri 11/27) | Canary confirms Fri 11/27 posted 4.69%: **+17 is like-for-like** |
| 10Y–2Y | **+16** (mixed-day) | +22 (Grid A, Canary same-day Thu) | Friday 10Y paired with Thursday 2Y |
| 3-month | **4.218%** (^IRX, discount basis) | 4.34% Thu (par / DGS3MO) | ~12bp basis gap, noted by Canary |
| DXY | **104.90** | 104.94 Fri evening (all Grid pages) | Evening read vs close |
| Gold | **$3,756.40** (GCZ26), +3.2% | ~$3,820, +5.0% (materials, tech, GC=F); ~$3,783, +3.95% (calendar) | December gold is in delivery; continuous symbols read a later month |
| Copper | **$5.578** (HG=F), +1.11% | $5.68, +2.9% (materials, industrials, tech; Fri evening) | Evening read; materials flags a tenfold volume jump as a contract switch |
| WTI | **$83.15** (CLF27 settle) | $83.07 Fri evening (most pages); energy notes CNBC's $83.15 settle | Evening read |
| Brent | — (not in facts.json) | $91.44 (tech) vs $91.63 (energy, semis, calendar) | Read time |
| Bitcoin | **$45,358** (Fri UTC bar) | "below $48,000" (tech), "under $49,000" (materials) | Headlines from earlier in the slide |
| Fed odds | next gate: pre-payrolls 91.5% / 8.5% | ~87.5% for 25bp post-payrolls (utilities, energy, XLC, via CNBC) | Before vs after the jobs print |

### B. Same factor, opposite reads

1. **The 10-year back over 5%: bullish or bearish for rate-sensitive equities?** Utilities: "this was not a rates rally ... investors bought them anyway, as shelter"; healthcare: "usually hurts a sector at 32x ... XLV held"; staples: "the cost." Real estate: "half of that condition is gone ... back to half size." Financials: the front end is "a rates squeeze on bank earnings," KRE under its 200-day all week. **Same factor, four sectors up, one down.**
2. **Growth.** Industrials: *"The data agrees"*, machinery upgraded to neutral on ISM 55.4. Discretionary: "the first soft one I've seen," "record clicks, empty aisles." Energy: diesel crack down a third week, "a demand signal." Materials: China PMI 49.4, metals up "on fear, not demand." Calendar: surveys say fine, payrolls say no, the bond market sided with the surveys.
3. **AI demand.** Semis: "Demand is fine at the chip level; the worry is one big customer's revenue," memory +8–12%, Musk on rising large-cluster rents. Tech: "who pays for the build-out," the first hard report of an AI lab behind plan. Industrials: power "still trades as AI beta." Utilities: CEG "better, not healed." Real estate: no data-center leasing news, DLR out of XLRE's top ten. Comm services: Alphabet +7.4% on a social-media post.
4. **Credit vs everything else.** Financials and tech: HY at 348, "better than I feared." Canary: "two stories, and they do not fit together": credit tightened 29bp while Bitcoin fell 24%, the dollar made a one-year high and real yields rose 12bp.
5. **Energy stocks vs the barrel.** Energy: WTI flat, crack -$9, XLE +2.0%: "rotation, not oil." Canary: oil "stopped moving on its own" (correlation up). Calendar: energy neutral, the Gulf premium out of Brent.

### C. Counts, bases and dates the pages differ on

- **NVIDIA multiple:** 14.9x trailing (semis) vs 8.4x forward (tech). **Micron:** 9.8x trailing (semis) vs 3.6x forward (tech); MU EPS estimate $38.19 (tech, Yahoo) / $38.21 (semis, Finviz) / $37.95 GAAP (EW).
- **NVIDIA next report:** Feb 24 (tech, earnings; yfinance) vs Feb 17 (semis; Finviz) vs Feb 16 (EW, expected).
- **Huang's next hearing:** "another Capitol Hill hot seat next week" (earnings, Stocktwits) vs "no date found" (semis).
- **XLU 200-day:** $43.89 (utilities) vs $44.28 (Canary's rotation table). **XLI distance to 200-day:** $1.78 (industrials, $172.43) vs "$2.34 under" (Canary). Different MA windows or bases; the sector pages set the stops.
- **SPY 200-day:** $734.65 (Canary, calendar) vs $732.42 (discretionary).
- **Payroll figure:** -6K read first-hand on semis, calendar, Canary, utilities, energy, comm services; Grid A and Grid B pages carried Reuters' headline only ("figure not read first-hand").
- **1-year returns:** XLV +21.5% (healthcare, 252 sessions) vs +22.5% (feed); XLE +40.9% vs +40.1%; SMH ~+21.9% vs +21.3%. The README scorecard uses the feed.
- **LULU EPS:** $1.01 Finviz vs $2.21 yfinance (earnings) vs $1.03 Yahoo (discretionary). **JNJ** Q4 estimate $2.01 vs $2.92 last week (healthcare, unreconciled).

---

## 8. MACRO CALENDAR IMPACT — Fed Week, With Three Flags Up

**What this week's data did to the posture.** It swapped the Council's fear for two harder problems. VIX cleared its 22 flag on every close and the term structure stayed in contango, so the fear posture of mid-November is over. In its place: **the 10-year back over 5.00%**, which held through a -6K payroll print, and **a growth flag** from that print. The calendar's verdict on the pair: *"The 10-year over 5.00% says the bond market expects tight policy, and a -6K payroll print says the economy may not take it."* The rest of the data argued the economy is fine (ISMs over 55, claims 181K, JOLTS 7.74M, GDPNow 3.1%, UMich 55.7), and the inflation inputs cooled for the first time since October. Net effect on the desks: positions held or added on their own rules early in the week (XLC, XLI, XLE, XLU), but no new size went in after Friday, and Ophelia stopped her duration add when the 10-year crossed back over 5%.

**Next week's gauntlet.**
- **Mon Dec 7:** NY Fed inflation expectations (prior 3.9%; ≥ 4.0% is a re-acceleration into the FOMC), 3-year auction (prior 4.627%; over 4.75% prices more than one hike), consumer credit. Friday's credit print posts. Arena lock 8:50 AM.
- **Tue Dec 8:** trade balance (cons -$120B; wider than -$130B is a Q4 drag), final Q3 productivity/ULC (ULC > 0% keeps labor-cost inflation alive), **10-year auction** (prior 5.020%; a stop over 5.05% holds the 10Y flag through the Fed). Synopsys and **Lululemon** after the close.
- **Wed Dec 9:** **FOMC 2:00 PM, SEP, press conference.** Consensus +25bp to 4.25%. Hold = 10Y under 4.90%; 50bp = 10Y over 5.15%; a 2027 median dot over 4.1% = higher-for-longer. Existing home sales (cons 3.68M; under 3.6M is a housing flag candidate). **Broadcom and Adobe** after the close; **NVIDIA's 10-Q extension ends by rule.**
- **Thu Dec 10:** **November CPI 8:30 AM** (cons headline 0.0%, core +0.2%). Core over +0.3% is a fourth hot print and the 10-year over 5.10%; core at or under +0.2% ends the streak and clears the CPI flag. Claims (cons 189K; over 215K is layoffs joining payrolls). 30-year auction (prior 5.441%; over 5.45% is long-end supply stress). **Costco** and Ciena.
- **Fri Dec 11:** Goolsbee, Waller, Cook, the first speakers after the meeting. Any of them ruling out January confirms a pause.
- **Following week:** ORCL Dec 14, MU and NKE Dec 17, GIS Dec 17, retail sales and PPI mid-December; the US–China truce expires Jan 10.

**The posture into Monday.** Bills first at **4.218%**. Duration: the third bought on the 10-year's second close under 5% stays; the rest waits for a weekly close back under 5.00%. Equities: eleven sector funds long on stops at or near their 50- or 200-days, XLK flat; no new size before CPI; gross exposure is raised over SPY's 200-day ($734.65), not under it. AI-capex underweight until NVIDIA files. Materials restricted while DXY sits over 101. The Council's own book is about 80% invested with ~20% cash, provisionally down ~2.1% on its first week, with one CORE stop (ORLY) for the tracker to rule on. Ophelia's sign-off is the summary: *"The Fed hikes Wednesday; CPI on Thursday tells us whether it was the last one."*

---

*Last updated by Saturday Research Crew: 2026-12-05 (Synthesis Agent, single-agent sequential run, on schedule, Saturday ~20:29 ET; STEP 0a input guard passed 5 of 5 at first look, no wait; all market data as of Fri 2026-12-04 closes)*
*Next update: Every Saturday 8:26 PM ET*
*Data sources: macro/facts.json (canonical macro, generated 2026-12-05), data/market_state.json (as_of 2026-12-04), the fifteen wikis in wiki/, portfolio/current.yaml, a Yahoo pull of the Council book's five names and SPY for the provisional mark*
