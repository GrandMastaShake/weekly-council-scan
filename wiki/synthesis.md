# Weekly Council Synthesis — Week Ending Friday, November 27, 2026

> ✅ **DATA FRESHNESS (STEP 0a INPUT GUARD, then STEP 0, both checked first). ALL FIVE GUARD CHECKS PASSED AT FIRST LOOK; NO WAIT. ALL FIFTEEN WIKIS ARE FRESH AND THE TRUTH LAYER IS CURRENT. THIS JOB RAN ON SCHEDULE (Saturday 2026-11-28, ~20:29 ET).**
>
> - **Input guard.** (1) `data/market_state.json` as_of **2026-11-27**, the week's last session (Thanksgiving closed, Friday a half session). (2) `macro/facts.json` generated **2026-11-28** (Canary Watch, commit 7a21a32). (3) No `stale: true` on WTI or gold: both are the feed's Nov 27 contract settlements (CLF27, GCZ26). (4) All fifteen wikis stamped on or after Nov 27. (5) `logs/cron.log` shows a START and an END for Grids A, B and C (Friday night), the feed builder (09:25–09:45), Semis + Economic Calendar (18:40–18:48), Earnings Surveillance (19:16–19:58) and Canary Watch (19:46–20:03); nothing was in flight. Canary's END landed 26 minutes before this job started.
> - **Fresh, stamped 2026-11-27 (Friday-night runs, Friday bars):** tech, financials, healthcare, industrials (Grid A); consumer-discretionary, consumer-staples, materials, real-estate (Grid B); utilities, energy, communication-services (Grid C). **Fresh, stamped 2026-11-28:** semiconductors, economic-calendar, earnings-surveillance, canary-watch. **No wiki is over the 7-day line. No stale page.**
> - **Every macro number below equals facts.json:** 10Y **4.936%**, 5Y **4.746%**, 2Y **4.61%**, 3M **4.153%**, 10Y–2Y **+33**, 10Y–3M **+78**, VIX **23.81**, SPY **$728.32**, DXY **104.01**, EUR/USD 1.0972, USD/JPY 159.281, WTI **$83.08** (CLF27), gold **$3,639.60** (GCZ26), copper **$5.517**, BTC **$59,866**, HYG **$76.61**, LQD **$104.00**, fed funds **3.75–4.00%**, stance **Hike**. All twelve sector ETF closes and week changes on the sector pages match facts.json to the cent.
> - **Two fields to read twice.** The **2Y (4.61%) is FRED's Wednesday Nov 25 print**, so the **10Y–2Y of +33** pairs Friday's 10-year with Wednesday's 2-year; same-day Wednesday is +24. Grid A's pages read Treasury's Friday par curve: 2Y **4.69%**, +6 bps Friday to Friday, and 2s10s **+25**. The two sources point opposite ways on the front end; section 7 carries it and the issue filed this run names it. And **credit was not readable on the Friday-night pages** (FRED timed out for Grid A, "last read 3.52%"); Canary fetched it through a second path: **HY OAS 377 (+25 bps), HY–IG 278, CCC 1,417**. The sector pages' "HYG +0.4% doesn't tell me spreads tightened" now has its answer: they widened.
> - **What the Friday-night pages could not settle.** WTI on the same contract was **-0.4%** (energy's "-$0.33" was right; tech's and financials' "-$0.90" crossed the December expiry). Gold settled **+3.6%** on GCZ26 (materials' "+4.4%" was a later continuous contract). Copper's week is **+0.73%** (materials' "+2.3%" crossed a roll).

---

## 1. CECIL'S SYNTHESIS — Fundamentalist Lens

**The prices went up and the numbers did not move.** Every multiple on the Grid rose on price alone: SMH to **23.8x** from 21.6x, NVIDIA to **16.0x** trailing from 13.5x (semis; tech's forward read is 9.1x), XLK to ~28.2x, XLI to ~26.6x, XLC to 17.1x. No estimate was raised to meet them. Cecil's line on Canary is the week in one sentence: *"Stocks went up 5.6% and high yield widened 25 basis points. That is the warning, not the bounce."*

**The market paid for troughs and fined peaks.** The cleanest pair on the Grid: **Analog Devices** beat, posted a record year (+38% revenue, $5.5B free cash flow), guided flat and fell **17.4%** in a day ("the market selling a peak, not a miss"); **Deere** missed by 4%, guided 2027 profit flat, called the bottom of large ag and rose **4.4%** ("an honest quarter, the one I respect"). The earnings page shows the same split by industry: DKS, DLTR, BBY, ANF and KSS beat and were paid; HPE (-16.3%), ADI and NTNX (-15.2%) beat and were sold, all in the Nov 24 session. A 90% beat rate among $10B+ reporters told you nothing about which side of that line a name sat.

**NVIDIA: one of three answers.** Huang's reinstatement answers who runs the company. It does not answer the reported SEC matter, and it opened a new question: S&P put the AA rating on watch negative, citing the board's five-day reversal after "input from senior levels of the US government." **He still does not start NVDA.** He holds the **MSFT** add (20.3x) and his LRCX third.

**Where he sees value.** **REGN at 13.7x** at a two-year closing high, "the quality name I'd own next." **TXN**, the only top-ten chip back over its 200-day. **XOM at 12.8x**, first on the energy list, after Sunday's OPEC+ meeting. **ETN**, still first on the industrials list and still not started: "the Street cut ETN and GEV again." **SYY at 15.4x**, 9.5% under target. **CMCSA at 7.4x** with 5.1%. **GM 5.8x, F 6.6x.** **NUE 10.8x and STLD 9.5x**, "the names I'd want, and the rule says no" (DXY restriction). **JPM** on the list while credit is unread. **CCI** at 5.1%, **SRE** at 14.3x and **BKNG** at 12.3x, watched.

**Traps, in his words.** **MU** at 3.2x forward with BNP halving its target: "cheap on a peak E is not cheap." **Charter** +19.5% at 3.4x: "I do not buy what I cannot explain." **Nike** +13.4% on no news and over its target: "a short squeeze or a relief rally, not a re-rating." **The miners**, "on estimates that still have to come down; Deutsche Bank has started." **Citi**: "a management shake-up is the start of answering a controls failure, not the end." **AMGN and GILD** over their targets; **Costco** at 44x after a $30 special; **Campbell's** 14% over target, "done"; **Altria–Imperial**, price and financing first.

**His book, marked by the pages.** Up: **TMUS +16.1%**, **VZ +14.1%**, **PPG 16% over basis**, **GE +13.4%**, **O 7.9% in the money**, **DTE +7.5%**, **LMT third +6.8%**, **AXP +4.9% on the week** (held; add line is its 200-day, 1.4% away). Down: **VST -19.3%** (the $112.89 line held), **LRCX third -16.3%**, **NFLX half -14.4%**, **UNH -13.7%**, **ELV -6.4%**, **SLB -5.4%** (from -12.5%), **CVS -1.5%**, **EOG -1.2%**. He adds to nothing this week.

**Dividend spreads that matter.** Against facts.json's **10Y 4.936%**: utilities' **2.79%** sits **-215 bps** under (from -212), staples' **2.46%** **-248 bps** (from -245), real estate's **3.34%** **-160 bps** (from -157). The gaps widened 3 bps and all three funds rose 2.4–4.0%: the proxies are still trading as low-beta stocks, not as bonds. Yields that clear the 10-year: **UVV 10.2%**, **BRT 7.6%**, **CTO 7.5%**, **SAFE 7.3%**, **GTY 6.9%**, **GIS 6.7%**, **VZ 6.0%** (~105 bps over), **MO 5.8%**, **NOMD 5.7%**, **O 5.5%**, **EIX 5.5%**, **CMCSA 5.1%**, **CCI 5.1%**. The carriers did their job twice, up in the selloff and up in the bounce, and comm services' Ophelia upgraded telecom yield to positive on it.

---

## 2. MARKY'S SYNTHESIS — Technician Lens

**The rules bought back what they sold.** SPY **+5.58% to $728.32**, QQQ **+7.0%** ($650.99), DIA **+5.5%** ($507.60), IWM **+6.7%** ($273.79). VIX **26.62 / 26.36 / 28.29 / 23.81**, Friday the low of the week; VIX/VIX3M backwardated Monday to Wednesday and **1.000** on Friday. **All twelve sector funds rose.** SPY is still **0.7% under its 200-day ($733.34)** and 3.8% under its 50-day ($757.20).

**Breadth by the Grid's own count.** Up on the week: **12 of 12**. **Above the 50-day: 7 of 12** (XLF, XLB, XLV, XLU, XLP, XLRE, XLY), from 3. **Above the 200-day: 7 of 12** (XLF, XLB, XLE, XLV, XLP, XLRE, XLY), from 4. Retaken: XLY's 200-day Monday, XLRE's Tuesday, XLB's Wednesday. Canary's index count agrees in direction: **63.5%** of S&P members over the 50-day, from 42.7%, and new lows zero on Friday. Market-wide only **37.6%**.

**The re-entry ledger.** Marky left last week long three funds at reduced size. He leaves this one long in nine of twelve funds:
- **XLY** re-long at **$116.93** (Mon, first close over the 200-day); +$3.04.
- **XLI** starter third at **$162.47** (Mon, close over $161.74 on volume); stop a close under $155.81.
- **SMH** long half at **$460.18** (Mon, close over $447.48 on volume). Two days later it was $422.46. **-4.4%**: "I didn't write an exit, and I should have." Out under **$418.41**.
- **XLRE** re-long at **$43.46** (Tue); **XLB** at **$51.21** (Wed), stop 30 cents under; **XLV** back to full at **$183.68** (Wed, second close over $181.30).
- **XLP** second half at **$92.68** (Fri, a 52-week closing high); **XLE** half at **$61.67** (Fri, over $61.29) — half size *because* the close was a 21M-share half session.
- **XLF** holds core and first add; the second add needs a **full-session** close over $57.21. Friday missed by 5 cents, and "I do not count a half-session close for an add."
- **Still flat, by cents:** **XLK** 54 cents under $160.69 (Monday had the close without the strength, Wednesday the strength without the close), **XLC** 47 cents under its 50-day ($107.95), **XLU** 18 cents under its 200-day ($43.91).

**The pattern underneath.** Last week's losers led (SMH +10.0%, XLB +7.88%, XLK +7.48%, XLC +7.45%) and last week's shelters lagged (XLU +2.44%, XLP +2.45%, XLE +1.92%), yet **XLP closed at a 52-week high and Duke made three**. Wednesday was the tell on five pages: an intraday flush (XLK $148.39, SMH $393.88 under last week's low, XLI $157.41, XLV $181.69, XLC $101.40) bought back to near the high on the week's heaviest volume. Higher lows on XLK ($148.09 → $148.39) and SMH's held close are the first buyers in three weeks.

**Correlations.** Ten of twelve rose again, now on the way up: XLK **0.946**, XLC **0.817** (+0.150), XLU **0.591** (+0.246). Only XLP (0.168) and XLE (0.113) are low. **What broke:** credit from equities (HY wider on a 5.6% rally), Treasuries from equities (TLT -0.22%, the bond rally was kept), and Bitcoin (+1.82%) and copper (+0.73%) from both.

**Levels that matter now.** XLK **$148.09 / $160.69**; SMH **$418.41 / $469.35**; XLI **$155.81 / $167.44**; XLB **$50.91**; XLE **$59.38 / $63.01**; XLV **$181.30 / $177.69**; XLU **$43.91 / $42.09**; XLP **$91.10 / $87.03**; XLRE **$43.09**; XLY **$115.03 / $123.75**; XLC **$107.95 / $104.85**; XLF **$57.21 / $55.86**. The tightest: XLV 1.6% over $181.30, XLP 1.7% over $91.10, XLB and XLRE 2.4% over their 200-days.

---

## 3. OPHELIA'S SYNTHESIS — Macro Lens

**The data took the growth scare back; inflation gave nothing.** Q3 GDP revised to **4.3%** (consensus 3.5%), Conference Board confidence **103.3** (consensus 92.5, the best since January 2025), claims **189K**, core capital-goods orders **+1.2%**, new home sales **+14.2%**, and Richmond's beat ended the five-miss regional streak. The soft spots are real but small: real spending **0.0%**, an advance goods deficit of **-$149.5B** (the week's one trigger, a Q4 drag), GDPNow down to **2.9%**. Inflation: core PCE **+0.3%** on the month, in line, and **3.3%** on the year, hot. The calendar's verdict: "a slowing economy, not a breaking one," with a Fed that has no reason to wait.

**The Fed.** facts.json stance **Hike**, fund rate **3.75–4.00%**, decision **Dec 9**. December odds were last read at about **95%** (CME FedWatch via AP, Nov 18), later reports near 99%; Grid A's secondary coverage puts it at 97% with a January hike at 63%. Nothing this week argued against it.

**Rates: the 5.00% clear held through a rally.** The 10-year closed **4.936%**, its second Friday under 5.00%, and did not give back last week's flight-to-quality gain while stocks rose 5.6%. 5Y **4.746%**, 3M **4.153%**, 10Y–3M **+78**. The breakeven sat at 2.15%, so the real 10-year is about 2.79% (Canary). Three desks named this as a condition: real estate goes back to normal size, the calendar starts **a third** of its duration add, and semis' Ophelia says it "buys duration, not semiconductors." The front end is contested (section 7).

**The rotation story: losers first, then the ones with orders.** At the sector level the week reversed last week exactly. Inside the sectors the leadership sorted by what could be sourced: **defense and aerospace** (RTX/NOC $3.6B Navy contracts, Boeing's 50-jet China order, LMT up four days) beat **AI power** (GEV and ETN gave back more than half of Monday by Wednesday; CEG made a new 52-week closing low); **retail beats** beat **AI-hardware beats**; Meta (+12.2%) beat Alphabet (+3.7%, with its debt costs now in the conversation).

**The cross-currents.**
- **Credit vs equities.** HY OAS **377**, HY–IG **278** (eighth print over 250), CCC **1,417** and EM **202**, all wider in an up week. Canary moved to **HIGH CAUTION** from ELEVATED on exactly this: "equities repaired, credit did not."
- **The dollar.** DXY **104.32** Monday, a 52-week closing high, **104.01** Friday. The materials restriction on new commodity longs stays on; healthcare and staples flag translation.
- **The Gulf.** Houthi strikes on Rabigh, **Ras Tanura** (loadings reported suspended) and **Jazan** (operations halted, one killed). Brent's expiring January contract **+3.1% to $95.44**, its Jan–Feb spread nearly doubled to ~$4.60; **WTI flat at $83.08**; the U.S. diesel crack narrowed ~$7. A Red Sea export problem, not a global shortage. **OPEC+ meets Sunday** on 2027 quotas.
- **China, both ways.** Beijing's market-support pledge (not stimulus) gave the CSI 300 its best day since October 2024 and lifted copper ~4% on Friday; the same week brought tariff proposals on 14 partners with a 20% China levy and a threat to double Beijing tariffs.
- **Washington in the boardroom.** NVIDIA's board took government input; the President floated a pardon and a stake; Huang sits for House interviews **Tue Dec 1** and testifies before Senate Banking **Thu Dec 3**. Healthcare got Cycle-3 prices (13 drugs, ~45%, first Part B) and a second Medicare Advantage proposal (~$107B reported) on the same Monday.

**Regime flags.** Two carried: **VIX > 22** (1.81 points from clearing; under 30 every close, so the freeze on new gross exposure lifts) and **CPI MoM > 0.3%**. **10Y > 5.00%** stays cleared. **NFP < 150K** is likely to raise Friday: the consensus (90K) is already under the line.

---

## 4. CONSENSUS SYNTHESIS

**Where all three agree.**
1. **The bounce is real on the tape and unconfirmed by credit.** Marky's rules bought back eight positions; Cecil and Canary point at a 25 bp HY widening through a 5.6% rally. Nobody calls the all-clear, and every re-entry carries a stop at or near its 200-day.
2. **NVIDIA got one answer of three.** Tech's Cecil does not start it, semis' Ophelia "stops cutting chips" but does not add before Thursday's hearing, semis' Marky adds nothing into Thursday. Three tests, one date: **Dec 3**.
3. **Peaks are sold, troughs are paid.** ADI and Deere, HPE and Dick's, GEV and Lockheed. The desks write it four ways and mean the same thing: the market is paying for an earnings path that bends up, not for a high one.
4. **The 10-year under 5% is now a usable signal.** Last week three desks got it and declined it as fear money. This week it held through a rally, and real estate, the calendar and semis all act on it, each in its own size.
5. **Bills first.** 3M at **4.153%** with a hike priced. Cash stays high on the calendar's note.

**Where they disagree.**
- **Size.** Marky's sector rules added back eight positions; Canary's Marky "takes the freeze off but does not add size" until a VIX close under 20 or SPY over $733; discretionary's Marky "doesn't add until VIX is under 20"; the calendar adds equity exposure only on a VIX close under 22. Same Monday, three thresholds.
- **The curve for banks.** Financials' Ophelia stays neutral because 2s10s "went the wrong way, to +25bp" on Treasury par. On facts.json's +33 her +30 gate is crossed; on the same-day Wednesday basis (+24) it is not.
- **AI demand.** Semis: Dell beat and raised, "AI demand remains firm," OpenAI–TensorWave 457MW. Industrials: "AI power boom reality check," GEV targets cut again. Utilities: CEG "not healed." Comm services and financials: who funds it (Alphabet CDS, SpaceX's $44B GPU financing, JPMorgan's $450B of AI bonds next year).
- **The shelters.** Staples and utilities made new highs; utilities' own wild card and staples' 30% scenario both warn that a risk-on month pulls money out of them.

**The single biggest risk: payrolls into the FOMC with credit already wider.** The consensus (90K) is under the flag, so a weak print raises a growth flag, but the dangerous print is the other one: **over 150K with AHE ≥ +0.4%** puts 50 bp December odds over 25% and the 10-year back over **5.00%** in one session. That would break the one signal three desks just acted on, hit the rate-sensitive re-entries (XLRE, XLY's housing names, XLU's approach) at once, and land with HY at 377, five days before a hike. Huang's Thursday hearing is the second binary in the same week.

**The single biggest opportunity: credit catching up.** Friday's HY–IG print posts Monday. If it tightens with stocks, the one missing confirmation arrives while the Grid is already positioned on its 200-days with tight stops, and Cecil's list (REGN, TXN, XOM after Sunday, ETN, SYY) has a reason to start. The quieter version is already paying: the duration third at 4.936% with a ~2.79% real yield, and a Council book up about 2.5% from Monday's open against SPY's 0.55%.

---

## 5. MONDAY WATCHLIST

*All fifteen wikis fresh. Levels are Friday Nov 27 closes from the sector pages; macro from facts.json. OPEC+ meets Sunday Nov 29; its outcome lands on Monday's open. Arena: week of Nov 30 is open on #229 (lock Mon 8:50 AM ET).*

**Macro gates (these outrank every ticker line):**

| Gate | Level now | Trigger | Action |
|---|---|---|---|
| **Credit, Mon** | HY OAS **377**, HY–IG **278**, CCC **1,417** (Thu 11/26) | Friday's HY–IG print: back toward 250 / through 290 | Tightening is the confirmation Cecil and Canary want; wider again keeps Canary at HIGH CAUTION and the re-entries on tight stops |
| **OPEC+ (Sun)** | Brent Jan **$95.44** (expires Mon); WTI **$83.08** | Higher 2027 baselines / quotas held tight | Energy: no new size before it. Brent under $90 takes the oil input out of CPI; a Brent print near $91 Monday may be the roll, not a drop |
| **VIX** | **23.81**; VIX/VIX3M **1.000** | Close **under 22** (flag clears) / **under 20** / over 30 | Under 22: calendar adds equity exposure. Under 20: Marky adds size. Over 30 on testimony day re-sizes the flag |
| **10Y** | **4.936%** | Back **over 5.00%** / under **4.75%** | Over 5.00% undoes the duration third and XLRE's size; real estate turns defensive over **5.30%** |
| **ISM Mfg, Tue 10:00** | cons **55.0**, prices 71 | **< 53**; prices **> 75** | Growth scare in national data tests XLI's $155.81 stop; hot prices keep the CPI flag into Dec 10 |
| **Payrolls, Fri 8:30** | cons **90K**, UR 4.1%, AHE +0.3% | **< 50K** or UR ≥ 4.3% / **> 150K with AHE ≥ +0.4%** | Weak: 10Y under 4.75%. Hot: 50 bp odds > 25%, 10Y over 5.00%. Calendar's remaining duration waits for this |
| **SPY** | **$728.32**; 200D **$733.34**, 50D $757.20 | Close over $733.34 | Canary's Marky adds size over $733; the calendar raises cash there if it needs to |
| **DXY** | **104.01** (104.32 Mon) | Weekly close **< 99** / **> 105** | Under 99 lifts the materials restriction; over 105 is Canary's red line |
| **NVIDIA** | $150.49 | Huang: House Tue, Senate Banking Thu | A new disclosure or China line is the bear case on two pages; S&P's watch can resolve within 90 days |

**Sector funds:**

| Ticker | Close | Position / trigger | Stop / invalidation |
|---|---|---|---|
| **XLK** | $160.15 | Flat. Close over **$160.69** on a top-half close with volume over 17.1M starts a third | Close under **$148.09** breaks the double low; then $145.27 |
| **SMH** | $440.06 | Long half from $460.18. Add on a close over **$469.35** | Close under **$418.41** is out (~-9%); then $393.88–400.06 |
| **XLC** | $107.48 | Flat. Close over the 50-day **$107.95** buys a starter | Starter stop under **$104.85**; under it, back to the $99.90 short watch |
| **XLF** | $57.16 | Core + first add. Second add on a full-session close over **$57.21** | That add stops under the 50-day **$55.86**; first add's line $54.46 |
| **XLI** | $165.56 | Starter third from $162.47. Second third over the 50-day **$167.44**; full over the 200-day $172.51 | Close under **$155.81** |
| **XLB** | $52.15 | Long from $51.21. Next $53.90. Commodity longs restricted (DXY) | Close under the 200-day **$50.91** |
| **XLE** | $61.67 | Long half from $61.67. Second half over the 20-day **$63.01** | Close under the 200-day **$59.38** |
| **XLV** | $184.20 | Full. Over **$185.36** opens $189.66 | Under **$181.30** takes the re-added half; under the 50-day **$177.69** the rest |
| **XLU** | $43.73 | Flat. Close over the 200-day **$43.91** buys a starter | Starter stop $42.82; under the 50-day **$42.09** turns bearish |
| **XLP** | $92.68 | Full (halves from $81.70 and $92.68) | New half under the 20-day **$91.10**; old half under the 50-day **$87.03** |
| **XLRE** | $44.14 | Long from $43.46. Overhead $45.63 | Close under the 200-day **$43.09**; Ophelia defensive under $42.13 |
| **XLY** | $119.97 | Long from $116.93. Overhead $123.75; no adds until VIX < 20 | Close under the 200-day **$115.03** |

**Single names and events:**

| Ticker | Level | Trigger | Note |
|---|---|---|---|
| **MRVL** | $140.54 | Tue AMC; whisper $1.14 (+3.6%); straddle ±13.7% | Custom silicon after the Google TPU report; -37.6% since its last print |
| **CRM** | $198.21 | Wed AMC; $3.45, whisper $3.65 (+6.4%); ±10.6% | The Council's one tracked print; tests whether software trades with retail or with hardware. SNOW the same night (whisper +11.7%) |
| **AI** (C3.ai) | $10.22 | Wed (moved from Dec 9) | Mean target 13% under price; revenue has to stop shrinking |
| **KR / DG** | $69.36 / $138.84 | Thu BMO; ±5.9% / ±8.8% | Grocer margin with food inflation; dollar stores after DLTR's +11% |
| **AEO / BLBD** | $22.65 / $56.98 | Wed / Wed | AEO 18% over its target into the print; BLBD's margins and Ford project |
| **REGN / TXN** | $992.14 / $281.85 | Cecil's next names | REGN 13.7x at a two-year high; TXN 5.4% over its 200-day |
| **XOM** | $160.18 (12.8x) | After Sunday | First on the energy list |
| **CEG / VST** | $238.10 / $122.65 | New 52-week closing low $235.28 (Wed) / Cecil's $112.89 line | The AI-power pair did not heal |
| **UNH / ELV** | $351.41 / $393.22 | Any final word on either MA proposal | Held, no adds; UNH reports Jan 12 |
| **MO** | $76.89 | Imperial decision reported by Dec 24 | Price and financing first |
| **CHTR / NKE** | $153.87 / $37.32 | No sourced cause for +19.5% / +13.4% | Cecil: no |

**The Council's own book (week of Nov 23, `portfolio/current.yaml`, 80% invested, 20% cash; closes from a fresh Yahoo pull this run; official scoring is Monday's tracker close).** **EIX** $63.53 (+0.9% from its $62.94 open; stop $59.80, week low $61.48), **TGT** $171.97 (+4.2%; stop $156.75), **ORLY** $96.28 (+4.0%; stop $87.95), **PG** $172.86 (+3.2%; stop $159.14), **SHW** $363.24 (+5.2%; stop $327.94). **No stop was touched.** Weighted, the book is about **+2.5%** from Monday's opens against **+0.55%** for SPY from its $724.33 open (provisional).

---

## 6. CROSS-SECTOR CONNECTIONS — The Hidden Wires

**Wire 1 — The governance chain: one board decision, eight sectors, and the bill.** NVIDIA reinstates Huang Monday → NVDA +31.5%, SMH +15.0%, XLK +9.0% → the Dow's 1,400 points led by Caterpillar and Nvidia → GEV +8.2%, ETN +8.0%, PRIM +12.2% (industrials), MU +19.0% → then S&P's watch and BNP's Micron cut give half of it back by Wednesday, and the AI-power names fade fastest (GEV and ETN -5% Tuesday; CEG to a new 52-week closing low; EQIX and DLR recover less than a third of last week). The second half of the wire runs through credit: Goldman and Apollo price a **$44B GPU financing** for SpaceX, JPMorgan sees **$450B** of AI bonds in 2027, aggregators cite record Alphabet CDS on **$51.36B** of quarterly capex, and Canary shows CCC at 1,417. Comm services' and financials' wild cards say the same thing: the AI question is moving from "how much" to "who pays," and the underwriters are where it shows first.

**Wire 2 — The rate chain, working this time.** 10-year **4.936%**, a second Friday under 5% → Freddie Mac's 30-year eases to **7.21%** from 7.28% → new home sales +14.2% → HD +6.8% and LOW +7.1% up every session (discretionary) → VMC +8.9%, MLM +8.4%, CRH +11.4% (materials) → XLRE back over its 200-day, SPG at a two-year high, O over its 200-day. But the front end did not follow: on Treasury par the 2-year rose 6 bps and 2s10s flattened, and the dealers that fell most last week rose least (GS +2.8%, MS +3.1%). Utilities caught 44% of the index bounce with its correlation to SPY up to 0.591: still not a rate trade.

**Wire 3 — The Gulf loop, and what it did not touch.** Houthi strikes at three Saudi sites → Brent's expiring contract +3.1% and its prompt spread nearly doubled → WTI flat, U.S. gas -7% on the January contract, the diesel crack -$7, MPC and VLO down in an up week (energy) → but the inflation input lands anyway: the calendar's ISM prices whisper is over 72 "with Brent and import prices both rising," and the CPI flag stays up into Dec 10. Add **sugar +10.2%** (tariff talk on Brazil, a weaker India crop) for HSY, MDLZ, KO and PEP, on top of a dollar at a 52-week high that already taxes their overseas sales (staples). OPEC+ on Sunday decides whether this wire stays live.

**Wire 4 — China, pulling both ways in one week.** Beijing's market-support pledge → CSI 300's best day since October 2024 → LME copper +4.4% Friday, FCX +4.6% and NEM +5.4% on the day (materials), ACMR +7.8% (semis), and Boeing's largest Chinese airline order since 2017 (industrials). Against it: tariff proposals on 14 partners with a 20% China excess-capacity levy, a threat to double Beijing tariffs, the BIS diversion rule for Singapore and four others, Blackwell racks reported in Shanghai, and a truce that expires **Jan 10**. Industrials' wild card is exact: aerospace, machinery and ag exports "sit between those two headlines."

**Wire 5 — The consumer triangle: confidence, retail beats, and a flat real wallet.** Conference Board **103.3**, claims **189K**, Redbook +11.3%, Adobe's Black Friday forecast over $13B → retail beats paid (DKS +14.6%, DLTR +11.2%, ANF +19.7%, KSS +19.5%) → XLY's round trip and Marky's re-entry → but real spending was **0.0%** in October, the goods deficit widened to **-$149.5B**, and Friday's payrolls consensus is **90K**. Discretionary's bear case notes the confidence survey closed Nov 17, before the worst of the prior selloff.

**Wire 6 — Washington in the shelter, again.** CMS Cycle-3 (13 drugs, ~45%, first Part B; Trulicity -84% per secondary coverage) and a second Medicare Advantage proposal (~$107B reported) on the same Monday → ELV -3.8% that day, then the managed-care names rose with the tape → healthcare's "the drug-price risk is now a schedule; the insurer risk is not." The same administration took a hand in NVIDIA's board, proposed new tariffs and floated "TrumpCare." Policy is a weekly input on four pages.

---

## 7. SECTOR CONTRADICTIONS — Where the Wikis Disagree

### A. Truth Layer — facts.json against the sector pages

facts.json wins on every row; the sector pages' numbers are recorded here, not restated elsewhere.

| Item | facts.json (gen. Nov 28) | What the pages say | Resolution |
|---|---|---|---|
| **2Y** | **4.61%** (FRED, Wed Nov 25) | Grid A (tech, financials, industrials, healthcare): **4.69%** (Treasury par, Fri), **+6 bps** W/W. Canary: 4.61%, "-19 bps" vs Wed Nov 18 | Day and basis. Friday-to-Friday on par the 2Y **rose**; Canary's -19 compares Wednesday with the prior Wednesday (4.80%, pre-rally). facts.json stays the number of record |
| **10Y–2Y** | **+33** (mixed-day) | Grid A: **+25** (par, Fri), "a bear flattener." Canary same-day Wed: **+24** | facts.json's +33 overstates the curve by pairing days. Financials' +30 gate: crossed on facts.json, missed on both same-day bases |
| **3M / 10Y–3M** | **4.153% / +78** (^IRX, discount basis) | Grid A: 3M **4.35%**, 10s–3M **+59** (par) | Basis; FRED's constant-maturity 3M was 4.34% Wednesday (Canary) |
| **10Y** | **4.936%**, +2.4 bps | Grid A 4.94% +2bp; Grid C, real estate +3bp | Rounding |
| **HY OAS** | not in facts.json | Grid A: "not re-sourced, last 3.52% (Nov 19)." Canary: **377** (Thu 11/26), +25 bps | **Canary is current.** The sector pages' credit reads are a week old; the widening they could not see is the week's main divergence |
| **WTI** | **$83.08** (CLF27), **-0.4%** | Energy: -$0.33 same-contract. Tech, financials, healthcare, industrials: "about -$0.90, provisional" | -$0.90 crossed the December expiry; energy was right |
| **Gold** | **$3,639.60** (GCZ26), **+3.6%** | Tech $3,668.50, materials ~$3,669 (GC=F), "about +4.4%"; feed's Finviz check @GC $3,681.10 | The continuous symbol is a later contract |
| **Copper** | **$5.517** (HG=F), +0.73% (Canary) | Tech, industrials, materials **$5.60**, "about +2.3%" | Materials flagged the Wednesday roll itself; Canary's figure stands |
| **DXY** | **104.01** | All pages 104.01 (Fri evening) | Match |
| **Sector closes / W/W** | 12 rows | All twelve pages | **12 of 12 match** |

### B. Same factor, opposite reads

1. **Equities vs credit on the same week.** Five sector pages opened price-trigger issues on moves over 5% (three more on policy, sugar and the Gulf), and Marky's rules bought back eight positions. Canary: "credit widened through a 5.6% equity rally, the opposite of what a durable bottom does," HIGH CAUTION. Financials' Ophelia stays neutral "because the widening I feared did not show up in HYG" — Canary shows it did show up in OAS. **Bull and bear on one factor: risk appetite.**
2. **The front end: rising or drifting lower?** Financials: "the 2-year rose because the Fed is still coming," 2s10s "moving away from Ophelia's +30bp line." Canary: "the 2-year is drifting lower against a priced hike," 10Y–2Y "+33." The calendar reads the bond market as "pricing a hike that ends a cycle." Same curve, opposite direction, and a gate that flips on which basis you take.
3. **AI demand.** Semis: "demand headlines still good; financing of that demand is the worry." Industrials: "AI Power Boom Reality Check" and target cuts. Utilities: the merchant pair "did not heal." Real estate: no leasing news; EQIX and DLR lagged. Earnings: the market is "fining AI-hardware earnings in the same week it bought NVDA back."
4. **Half-session signals.** Marky took XLP's second half and XLE's half on Friday's half-day closes; XLF's Marky refuses a half-session close for an add; XLK's Marky does not count Friday's 7.0M print; XLV's Marky says the 5.3M print "tells me nothing." Same rulebook, two treatments of one session.
5. **The shelters.** Staples: "a staples fund at a high with VIX still at 24 is doing its job." Utilities: "Duke and WEC at highs are the sector telling you what it is paid for," and in the same page's wild card, a risk-on month "could see them lag outright."
6. **China.** Materials: a stock-market pledge, "not a stimulus package," no trigger. Industrials and semis: the China order book and the Beijing rally are real flows the same week tariffs were threatened. Nobody calls the net.

### C. Counts, bases and dates the pages differ on

- **When BNP cut Micron.** Tech: Tuesday (MU -11.0% that day on the downgrade). Semis: "BNP cut MU to Neutral Wednesday," MU -4.53% that day. Both cite #232; neither read the note.
- **Brent.** Tech and industrials: **$90.84** (BZ=F, now February). Energy, semis, calendar: **$95.44** (January settle). Both right on their contract; the January contract expires Monday.
- **Wednesday's Nasdaq.** Discretionary: "Wednesday's 4% Nasdaq drop... was erased Friday." Semis and the calendar: down as much as 4% intraday, **closed -0.62%**.
- **XLU's 200-day.** Utilities: **$43.91**. Canary's rotation table: $44.33. Under either way.
- **SPY's 200-day.** Discretionary: **$730.98**. Canary and calendar: **$733.34**.
- **December hike odds.** ~95% (AP, Nov 18) and later ~99% (calendar, semis, facts.json); 97% with January at 63% (Grid A, secondary). Not re-pulled after PCE anywhere.
- **UMich November.** Discretionary: "conflicting secondary figures" (71.8 vs 51.0). Calendar: final **51.5**, prelim 51.0 (Finviz). The calendar has the release.
- **NVIDIA's multiple.** Tech 9.1x forward; semis 16.0x trailing. Basis, not conflict.
- **NVDA's next report.** Feb 17 (Finviz, semis), Feb 24 (yfinance), Feb 16 (Earnings Whispers).
- **CRWD and ZS.** Last week's earnings board: Dec 1–2. This week both feeds date them Nov 23; unreconciled on the earnings page.
- **SMH 1-year.** Semis ~+29% (from the late-Nov 2025 close). Feed: +25.3% (d52w).

---

## 8. MACRO CALENDAR IMPACT — Payrolls Week, Then the Fed

**What this week's data did to the posture.** It moved the Council from "defensive and still" to "repaired on the tape, waiting on credit." The growth scare lost its data: GDP 4.3%, confidence 103.3, claims 189K, core capex +1.2%, Richmond's beat. Inflation did not give: core PCE 3.3% on the year, Brent +3.1%, sugar +10.2%, a dollar at a 52-week high. The 10-year held under 5.00% through a 5.6% rally, which three desks had named as a condition, and they acted on it: the calendar starts **a third** of its duration add (the rest after payrolls), real estate goes back to normal size, semis stops cutting. VIX closed under 30 every day, so the calendar lifts its freeze on new gross exposure, but adds equity only on a VIX close under 22. Two regime flags carried (VIX, CPI); the goods-deficit trigger hit.

**Next week's gauntlet, in order (wiki/economic-calendar.md):**
- **Sun Nov 29 — OPEC+ ministerial** on 2027 quotas and baselines. Higher baselines into a forecast 2027 surplus is energy's bear case; tight quotas with Saudi sites under attack its bull case. Energy adds no size before it.
- **Mon Nov 30 — Chicago PMI** (cons 54.6; **< 52** restarts the regional miss streak at national scale), **Dallas Fed** (cons 10.2; < 5 with Brent at $95), Friday's credit print, bill auctions (3M prior 4.180%). Brent January expires.
- **Tue Dec 1 — ISM Manufacturing** (cons 55.0; **< 53** = growth scare; prices cons 71, **> 75** keeps the CPI flag), **JOLTS** (cons 7.46M; < 7.0M = labor demand cracking), Bowman testifies, Huang's closed-door House interviews, **Marvell** after the close. Industrials' Marky: an ISM that follows the regional surveys down tests his $155.81 stop.
- **Wed Dec 2 — ADP** (cons 80K; < 50K puts NFP at risk; > 120K revives 50 bp talk), **CRM and SNOW** after the close, AEO, BLBD, C3.ai.
- **Thu Dec 3 — ISM Services** (cons 54.5; prices > 73 = services inflation sticky), **claims** (cons 195K; > 215K = layoffs), **Huang before Senate Banking** (a VIX close over 30 that day re-sizes the flag), KR and DG before the open.
- **Fri Dec 4 — November payrolls** (cons **90K**, UR 4.1%, AHE +0.3%): under 150K raises the NFP flag (the base case); **< 50K or UR ≥ 4.3%** is a hard-data growth scare and the 10-year under 4.75%; **> 150K with AHE ≥ +0.4%** pushes 50 bp odds over 25% and the 10-year over 5.00%. UMich prelim (cons 52.6; 1-year expectations ≥ 4.0% = re-acceleration).
- **After it:** FOMC **Dec 8–9** with **Broadcom and Adobe** the same evening, November CPI **Dec 10** (core has run hot three months straight; one more makes a flag), Costco Dec 10, Oracle Dec 14, Micron and Nike Dec 17, the China truce Jan 10, Virginia's NEE–Dominion decision by Jan 11.

**The posture into Monday.** Bills first at 4.15%; a third of the duration add on, the rest after Friday; nine funds long at reduced or full size on stops that sit at or just under their 200-days, three flat by cents; no new size until credit confirms, a VIX close under 22, or SPY back over $733.34. Ophelia's sign-off is the summary: *"The Fed hikes on the ninth either way. Payrolls decide whether it's the last one."*

---

*Last updated by Saturday Research Crew: 2026-11-28 (Synthesis Agent, single-agent sequential run, on schedule, Saturday ~20:29 ET; STEP 0a input guard passed 5 of 5 at first look, no wait; all market data as of Fri 2026-11-27 closes, a half session after Thanksgiving)*
*Next update: Every Saturday 8:26 PM ET*
*Data sources: macro/facts.json (canonical macro, generated 2026-11-28), data/market_state.json (as_of 2026-11-27), the fifteen wikis in wiki/, portfolio/current.yaml, a Yahoo pull of the Council book's five names and SPY for the provisional mark*
