# Weekly Council Synthesis — Week Ending Thursday, December 24, 2026 (holiday week; markets closed Friday, December 25)

> ⚠️ **STALE INPUTS, NAMED FIRST (STEP 0a INPUT GUARD, then STEP 0). TWO OF THE FIVE GUARD CHECKS FAILED AND STILL FAIL AFTER THE FULL 90-MINUTE WAIT: (1) `data/market_state.json` is as_of 2026-12-18, NOT this week; (3) `macro/facts.json` carries `stale: true` on WTI AND GOLD. Both have one cause: the data feed wrote no file for the holiday week. This page is published under the guard's 90-minute rule and the run ends PARTIAL.**
>
> - **What is stale.** The feed's writer refused Friday Dec 25 ("no SPY bar dated 2026-12-25 ... a holiday cannot be told from a late post, so no earlier session is substituted"; feed END line, Sat 09:29 ET). The week "stays owed and the next run writes it, a week late, on purpose." So: **`data/market_state.json` as_of 2026-12-18** (its index, sector, rates and commodity blocks are last week's), and **WTI $81.25 (CLF27, as_of 2026-12-18, ⚠️ STALE) and gold $3,659.10 (GCZ26, as_of 2026-12-18, ⚠️ STALE)** in facts.json. The January WTI contract behind that number has expired. Neither is quoted below without the label. No substitute was fetched for them. For direction only, and not this page's number: the energy desk reads February WTI at $80.93 on the Dec 24 bar, +$0.24 on the week.
> - **Input guard, as checked at 20:29 ET and every ten minutes to 21:59 ET.** (1) market_state as_of 2026-12-18: **FAIL.** (2) facts.json generated **2026-12-26** (Canary Watch, commit 1e6a7e2, 19:55 ET): pass. (3) stale flag on WTI and gold: **FAIL.** (4) All fifteen wikis stamped on or after Dec 25: pass. (5) cron.log shows a START and an END for Grids A, B and C (Friday night), the feed builder (Sat 09:25–09:29), Semis + Economic Calendar (18:40–18:47), Earnings Surveillance (19:16–19:52) and Canary Watch (19:46–20:01); nothing in flight: pass. Nothing changed during the wait, and nothing could have: the feed job had already finished and deferred the week.
> - **What is fresh.** Stamped 2026-12-25 (Friday-night runs, Thursday Dec 24 bars): tech, financials, healthcare, industrials (Grid A); consumer-discretionary, consumer-staples, materials, real-estate (Grid B); utilities, energy, communication-services (Grid C). Stamped 2026-12-26: semiconductors, economic-calendar, earnings-surveillance, canary-watch. **No wiki is over the 7-day line.** facts.json is one day old.
> - **Every macro number below equals facts.json:** 10Y **5.028%**, 5Y **4.862%**, 2Y **4.85%** (FRED, Tue 12/22), 3M **4.33%**, 10Y–2Y **+18**, 10Y–3M **+70**, VIX **14.82**, SPY **$740.23**, DXY **106.06**, EUR/USD 1.0675, USD/JPY 161.81, copper **$5.455**, BTC **$49,856** (Fri 12/25 UTC), HYG **$76.37**, LQD **$103.04**, fed funds **4.00–4.25%** (hiked Dec 9), stance **Hike**. WTI and gold as above, stale. Sector week changes in this page are facts.json's **price-only** figures; the sector pages measure against dividend-adjusted Dec 18 closes and read 0.2 to 1.0 points higher (section 7A).
> - **Fields to read twice.** "The week" is **four sessions**, Friday Dec 18 close to Thursday Dec 24 close; Thursday ended at 1:00 PM. **Eleven SPDR sector funds went ex-dividend Monday**, which is why XLP is -0.15% in facts.json and +0.86% on its own page. The **10Y–2Y +18** pairs Thursday's 10-year with Tuesday's 2-year. **Credit is read again:** HY–IG **259 bps** (Wed 12/23), and the backfill shows a **288** peak on Dec 15 that last week's page could not see. **Index levels for QQQ, DIA and IWM** in the README come from a fresh Yahoo pull of Dec 24 closes, because the feed's index block is last week's.

---

## 1. CECIL'S SYNTHESIS — Fundamentalist Lens

**The week's valuation story: nobody reported, and price did the talking.** No tracked name printed. The only $10B+ reporter on the whole calendar was Paychex, a 1.8% beat and a 1.9% day. So the week re-priced businesses on policy and deals instead of on quarters, and it sorted them cleanly.

**Marked down for a reason: the chip-tool makers.** Congress passed the Export Controls Modernization Act 331–0, and the bill reaches servicing of tools already installed in China. Applied Materials **-9.4%**, KLA **-9.3%**, Lam **-9.2%**, ASML -6.3%. Semis' Cecil: *"The bill changes my equipment math ... that's recurring revenue, not just new orders, and KLA at 34.8x doesn't price it."* His own Lam third is now **-22.2%** and he adds nothing until the exemptions can be read. S&P cut NVIDIA to AA- with a negative outlook; at **8.5x forward (15.2x trailing)** it stays a pass: "the downgrade names the same control weaknesses I have been waiting to see sized." Micron at 6.9x trailing fell every session since its report.

**Marked up to full prices: nearly everything else.** Visa (**26x**) and Mastercard (**30x**) closed at two-year highs on their own holiday data: "good businesses at full prices." Welltower is 1.3% from its mean target with an RSI of 74 and a 1.3% yield. Disney at 15.8x after a record opening is "a good business at a full price." Verizon, Berkshire, Cisco, Palo Alto, AppLovin, Edison, ConEd, Altria, Amgen and Travelers all sit **over** their mean targets; PepsiCo and Regeneron are at theirs. GE Aerospace is at 38.5x.

**Value against traps, across the Grid.**
- **Cheap and acted on:** **Exxon**, a starter at **$160.16**, three closes over its 200-day at 13.1x with 15% to target; it was first on his energy list. **Verizon**, a third **trimmed at $50.86** by rule; the rest is +23.1%.
- **Cheap and on the list:** **TXN and ADI** ("where I'd put new money, slowly": they lost 2% in a week the tool makers lost 9%). **UPS 14.2x**, the first industrial he would look at. **ETN 20.5x**, passed again at $329 "because durable goods just told me orders fell." **Sysco 13.5x.** **SRE 14.5x**, 22% to target. **Avista 13.2x and 5.4%**, "the cheapest thing here." **Booking 12.5x**, 40% under target. **Target 16x**, new on the list after -5.3% on no news. **Digital Realty**, 27% under target, waiting for a lease.
- **Cheap and trapped:** **CRH 15.3x**, 36% under target, and **Nucor 11.0x**, two dollars from its high: both locked out by the dollar restriction, and "I missed it and I don't chase it." **Pfizer 9.1x, BMY 8.5x**: "cheap for the same reasons as last week." **Citi 8.5x, BAC 9.2x**: under their 200-days until January's numbers. **Altria 13x**: about to carry a share of a $38.6B bid for Imperial, "and until I've seen what it borrows I can't call the 5.7% yield safe." **General Mills 10.2x and 7.9%**: bounced before the cost read he is waiting for.
- **Priced, not chased:** **GM 6.2x** after +7.7%. **Cliffs**, +31% in two weeks on one upgrade. **Tesla 182x.** **GEV 30.8x**, flat in a +2.2% week for its sector: "momentum names that stop leading on good weeks are ones I watch from outside." Broadcom, 8% over its 200-day. The regulated utilities at 18–19x: "I waited for yields and missed 3% ... not chasing."

**Dividend-yield spreads that matter.** The 10-year at **5.028%** and the bill at **4.33%** set the bar, and every carry gap widened again: **XLU 2.78% → -225bp** (from -220), **XLP 2.41% → -262bp** (from -257), **XLRE 3.30% → -173bp** (from -168). **Verizon's cushion over the 10-year shrank from about 85bp to about 50bp** as the stock rose and the yield rose, which is half of why he trimmed. What still competes with bills: **GIS 7.9%**, **Altria and Edison 5.7%**, **VZ and Realty Income 5.5%**, **Avista 5.4%**, **KMB 5.0%**, **Campbell's 4.9%**, **Comcast 4.8%**, **CCI 4.6%**. Bills beat every sector ETF yield on the Grid for another week.

**His book, marked by the pages.** Up: **GE +26.1%**, **VZ remainder +23.1%**, **TMUS +18.0%**, **LMT third +10.2%**, **PPG +8.8%**, **DTE +7.5%**, **CMCSA +7.1%**, **O 6.9% in the money**, **PLD add +3.2%**. Down: **LRCX third -22.2%**, **UNH -13.9%**, **SLB -10.3%** (sold on a close under $41.65), **NFLX half -7.8%**, **ELV -7.7%**, **CVS -4.1%**, **VST -2.2%**, **EOG -1.9%**; **AXP** still 4.0% under its 200-day add line. Every loser but Lam improved. Two actions again, one buy and one trim, in a week the index rose 1.8%.

---

## 2. MARKY'S SYNTHESIS — Technician Lens

**The index took back its averages on a half day.** SPY closed **$740.23, +1.77%**: $731.48, $728.70 (Tuesday, the only down day), $734.44, $740.23. It is back over its 200-day (**$737.04**) by $3.19 and its 50-day (**$738.61**) by $1.62, for the first time since mid-November, and about 5% under its record close. Both crosses happened Thursday, in a session that ended at 1:00 PM.

**Breadth did more than the index.** S&P members over their 50-day: 42.0 → **40.2** (Tuesday, a fifth of a point from red) → 46.1 → **52.3%**; over the 200-day **58.0%**. Advancers beat decliners all four days; 13 new highs, 0 new lows (33 new lows on Dec 16). RSP +1.31% against SPY +1.77%. Canary's Marky: *"This is the week breadth did the work, not the index."* His two turn conditions from last week, SPY over its 200-day and more than half of members over the 50-day, were both met on Thursday's close. Market-wide, only 38.7% of stocks are over their 50-day.

**Nobody owns protection.** VIX **17.00 / 17.35 / 15.68 / 14.82**, the lowest close since Sep 22; VIX/VIX3M **0.792**, the steepest contango since August; VVIX 79.12, a one-year low; equity put/call **0.44**. "The trigger is green. The cushion is thin."

**The desks' trades.** Four entries or adds, two rule changes, no exits:
- **XLI** second third at Tuesday's **$166.44** (two closes over the 50-day, the second on the day the AI-power names were sold).
- **XLE** second half at Monday's **$60.55** (over the 20-day); full from $60.10, stop raised to the 200-day.
- **XLU** starter Monday at **$42.84** (over the 50-day), full Thursday at **$43.69** (over the 200-day); average $43.27.
- **XLC** stop raised from $104.51 to the 200-day (**$110.59**) after Tuesday's close over $116.
- **SMH: adds switched off.** Tuesday's $443.85 close fell back inside the Dec 17 breakout gap; Wednesday's low held the gap floor by 78 cents.

Net: **long XLC, XLE, XLU, XLRE, XLY (full), XLI (two thirds), XLK and SMH (a third each); flat XLF, XLV, XLP, XLB.** Eight funds long, from seven. Three of the four flat funds finished within 13 cents of their re-entry line.

**The pattern across the Grid is Thursday's 1:00 PM close.** XLF closed **7 cents over** its 50-day, XLV **13 cents over**, XLP **4 cents under**, XLU 36 cents over its 200-day, XLRE **2 cents under** its 52-week closing high, XLC 58 cents under its own. Volume ran a third to two thirds of normal everywhere (XLF 24M a day against 56M; XLI 5.4M against 9.8M; XLE its lightest week since October). Financials' and healthcare's Markys refuse to count a half session; utilities' Marky counted it and bought. Section 7 has the disagreement.

**Levels that matter (Thursday closes, dividend-adjusted bars from each page).** XLK $167.56: **$168.83** 50-day, **$173.23** 200-day (add), $160.45 (failed breakout). SMH $448.65: resistance **$453.03–457.79**, support **$436.10–442.50**, stop $413.06. XLF: **$56.03**. XLV: **$181.35**, then $184.62. XLP: **$89.05**. XLB: **$50.38**. XLI: **$171.32** 200-day (last third), $165.88 (second third off). XLE: **$63.03** 50-day, $59.62 stop. XLU: $43.33, **$42.84** stop. XLRE: **$45.19**, $42.83 stop. XLY: $114.99 stop. XLC: **$118.61** target (a third comes off), $110.59 stop.

**Overbought where the money went.** RSI 70.1 on XLRE and 70.0 on XLC; Welltower and American Tower 73.6, Cisco 76.5, Palo Alto 72.2. Seven straight up closes on XLF, XLV, XLE and XLU.

**Correlations came apart.** Nine of twelve fell: XLK 0.926, XLI 0.883, **SMH 0.825** (from 0.910), XLY 0.796, XLC 0.688, XLB 0.635, XLRE 0.447, **XLP 0.241**. The exception is **XLE, 0.549 from 0.342**, and 0.140 two weeks ago: "Oil stocks have stopped being a diversifier while the rest of the table became more of one." No flip.

---

## 3. OPHELIA'S SYNTHESIS — Macro Lens

**The regime, in the calendar's words: "growth slowing toward 1%, inflation at 3.4%, a Fed about to hike, a 10-year over 5%, and an equity market that isn't worried."** Last week's thesis was a firm consumer, a breaking housing market, sticky pipeline prices and a Fed likely to hike into it. Three of the four held. "Firm demand" is the one she marks down.

**Housing: confirmed, and worse.** New home sales fell **11.1% to 0.562M** against 0.652M, with October cut by 69,000: the **sixth straight housing release under consensus**, the calendar's one live bias for Monday. Freddie's 30-year went back up to 7.21%; MBA's is 7.30%.

**Inflation: stuck.** Core PCE +0.2% on the month, in line, but **3.4% on the year, the highest since November 2023**; headline 3.8% against 3.7%. January is still about 85% priced (FedWatch, second-hand).

**The consumer: split down the middle.** Spending +0.4%, Redbook +11.6%, Mastercard's holiday count **+5.7%**, claims **181K**. Against that, the Conference Board index fell **10.2 points to 92.2**, the biggest drop since August 2021, in a survey that closed Dec 16, the day of the market's low. "People are spending and say they feel worse. I weight the spending, but a ten-point drop isn't noise."

**Business: the new weak spot.** Durable goods **-1.6%** against -0.6%; core capital-goods orders -1.5%. The Atlanta Fed cut its fourth-quarter estimate to **0.8% from 1.5%**. "That has a name, and I'm not using it on one week of data."

**The bond market moved.** The 10-year closed over 5.00% on **all four days** and ended at **5.028%** (+4.9bp); every maturity rose 4 to 6bp, so the curve moved up rather than changing shape (**10Y–2Y +18, 10Y–3M +70**). The 3-month bill auction cleared 4.345%, the page's line for a fully priced January; a 5-year TIPS sold 35bp above the last one. Real 10-year about 2.86%. TLT -0.83%, its lowest close since Nov 17. Her duration add at 4.883% is 14.5bp underwater: "I was early and I stop defending it."

**More agreed with stocks than last week.** HYG **+0.43%** to $76.37, copper **$5.455** (+1.3%), Bitcoin **$49,856** (+9.1%), and HY–IG narrowed to **259 bps**. The dissent is all rates and the dollar: **DXY 106.06**, a second full week over 105, sterling at a one-year low. **WTI ($81.25) and gold ($3,659.10) are stale, as of Dec 18;** Canary: "this page is blind on oil and gold this week." The energy desk's account, for direction: Brent spiked to $93.90 Tuesday on tanker strikes reaching Basra and gave it back Wednesday.

**The rotation story: out of chips, into everything else.** On price, nine of twelve funds rose and **six beat SPY**, against two last week, and last week's two leaders are at the bottom: **SMH -4.67%, XLK -0.42%**. The leaders were communication services (**+3.54%**) and energy (**+3.38%**), then industrials, financials, real estate and healthcare. The "safe" funds rose with yields, not against them. Canary: "That is what broadening looks like, and it is also what a market looks like when its leadership is being sold."

**Flags and verdicts.** Calendar: **three flags, "the same count with a worse mix"**: 10Y > 5.00% **re-raised**, housing **hardened**, NFP carried; VIX **cleared**. Six triggers hit. Canary: **HIGH CAUTION, unchanged**; breadth yellow → green on one half session; one strict criterion met (HY–IG over 250). Five sector trigger issues (#292–#295) plus the regime issue (#296). Ophelia: *"I asked for two things and got one ... I'm keeping the cash until the bond market agrees with it."*

---

## 4. CONSENSUS SYNTHESIS

**Where all three agree.**
1. **Don't trust a half day.** Every page flags the volume. Tech's Marky gives the held breakout "half credit"; financials' and healthcare's Markys will not count Thursday's close; industrials' Ophelia wants the breadth "confirmed in January"; Canary's upgrade "rests on a half day"; Cecil made two trades all week.
2. **The 10-year over 5.00% is the fact of the week.** It is the calendar's re-raised flag, real estate's half-size rule, utilities' and staples' widening carry gap, Verizon's shrinking cushion, tech's and semis' missing condition, and the reason Ophelia's cash slice did not go on with SPY over its 200-day.
3. **Chips are out of the lead and stay small.** Marky's adds are off; Ophelia: "Marky can keep his third. I don't want more"; Cecil buys no tool maker before January's guides.
4. **The rally broadened for real, on thin volume.** Sixteen of eighteen industrials, all 21 healthcare names, all 23 utilities, all thirteen energy, real estate and communication-services large caps, sixteen of seventeen financials.
5. **Bills first**, at 4.33%.

**Where they disagree.**
- **Trend against macro, wider than last week.** Marky's sector desks are long eight funds and added to three. Ophelia holds all the cash, cut real estate to half **at its 52-week high**, and marked cyclicals "leaner" the week industrials' own Ophelia raised aerospace, defense and transports a notch each.
- **Is Thursday a signal?** Utilities' Marky went to full on it. Financials', healthcare's and staples' Markys are waiting for a regular session. Canary's Marky has both his conditions and the verdict did not move.
- **The consumer.** The calendar weights the spending. Financials' wild card is that the card networks "are carrying a bank fund" on spending that may have been "pulled forward or put on credit." Staples got "a reason to be bought" and wasn't.
- **AI power.** Utilities has a signed 20-year contract and an auction at the cap. Industrials' power names went nowhere and SoftBank shelved its data-center IPO. Real estate's data centers lagged with no lease found.
- **Value against rule.** Nucor is two dollars from its high and CRH 36% under target; the dollar rule still forbids both.

**The single biggest risk: the bond market finishing what it started, in a week when nobody is hedged.** The calendar puts "$100-plus billion" of 2-, 5- and 7-year notes (the usual scale; sizes not retrieved) on Monday and Tuesday in holiday trading with the 10-year already over the line, then the FOMC minutes land Wednesday at 2:00 PM. A 10-year close over **5.10%** says January and more; **5.25%** is the calendar's crisis line and where Ophelia cuts duration. It would land on VIX 14.82, equity put/call 0.44, eight funds long, two sector funds at RSI 70, and bond proxies that just rose 2–3% with no help from rates. Close behind: the President's signature on the export bill and Beijing's rare-earth answer.

**The single biggest opportunity: the broadening confirmed on a full session.** XLF needs one regular close over **$56.03**, XLV a second over **$181.35**, XLP one over **$89.05**, XLB $50.38, XLI $171.32. If the minutes show doubt and the 10-year closes the week back under **5.00%** with SPY over **$737.04**, Ophelia's first slice goes on and Canary's breadth upgrade is confirmed. The names the desks want are not the ones that ran: TXN and ADI, UPS, Sysco, Avista, SRE, Booking, Target, and Exxon already started.

**Cash posture.** Hold. Do not chase the half-day closes and do not raise more. The Council's own book (section 5) is provisionally about **+1.3%** against SPY's **+1.2%** from Monday's open, with one stop fired, and comes into the week about **27%** in cash unless Monday's scan redeploys it.

---

## 5. MONDAY WATCHLIST

*All fifteen wikis fresh. Levels are Thursday Dec 24 closes from the sector pages (dividend-adjusted bars); macro from facts.json. ⚠️ WTI and gold are stale (Dec 18). Second holiday week: full day Thursday Dec 31 (not confirmed), closed Friday Jan 1. Arena: week of Dec 28 is open on #284.*

**Macro gates (these outrank every ticker line):**

| Gate | Level now | Trigger | Action |
|---|---|---|---|
| **2Y and 5Y auctions, Mon** | 5Y **4.862%**; priors 4.700% / 4.719% | 5Y clears **over 4.90%** | "No buyers at these yields"; the minutes land on a market already pushed |
| **Goods trade balance, Mon** | cons -$145.8B; prior -$149.7B | Wider than **-$150B** | More Q4 drag; GDPNow lower on Jan 4 |
| **Case-Shiller, FHFA, 7Y auction, Tue** | cons 2.4% Y/Y; -0.1% M/M; 7Y prior 4.708% | Case-Shiller **< 2.0%** or FHFA **≤ -0.3%**; 7Y **≥ 5.00%** | Prices join volumes in the housing break (six misses running: consensus may be too optimistic) / the belly joins the 10-year |
| **FOMC minutes + Chicago PMI, Wed** | 10Y **5.028%**; PMI cons 56.6 | 10Y close **> 5.10%** or January odds > 90% / close **< 5.00%**; PMI **< 52** | January and more / doubt / factories join durables. The only 🔴 day |
| **Claims, Thu** | cons 185K; last 181K | **> 215K**; continuing > 1.75M | Layoffs join the growth scare |
| **10-year** | **5.028%** | Weekly close **under 5.00%** / over **5.25%** | Clears the rates flag, real estate back to normal, Ophelia's slice (with SPY over $737.04) / crisis line, she cuts duration; real estate defensive over 5.30% |
| **SPY** | **$740.23**; 200-day **$737.04**, 50-day $738.61 | A full-session close back under both | Thursday was a holiday print |
| **Breadth** | S&P **52.3%** over the 50-day | A full-volume close **over 50%** / under 40% | Confirms Canary's green / red |
| **Credit** | HY–IG **259** (Wed 12/23) | **Under 250** / back over 288 | Canary green and Cecil changes his mind / the Dec 15 peak retaken |
| **VIX** | **14.82** | A close over **22** | Re-raises the flag just cleared |
| **DXY** | **106.06**; 52W closing high 106.62 | Through 106.62 / weekly close under 99 | Materials restriction stays on / lifts |
| **Oil** | WTI **$81.25 ⚠️ STALE (Dec 18)**; energy desk: Feb $80.93 | February WTI **under $80**; Gulf headlines | Energy's Marky takes half off on a failure at the 50-day with crude under $80 |
| **Export bill** | Unsigned as of Dec 25 | Signature and a rare-earth response / delay | SMH $436 goes, then $413 / the gap to $457.79 can fill |

**Sector funds (Marky's rules, from each page):**

| Fund | Close | Position | Add / Entry | Stop / Warning |
|---|---|---|---|---|
| XLK | $167.56 | One third, ref $165.23 | Close over **$173.23** (200-day) on volume over the 20-day → second third | Close under **$147.86**; under $160.45 = failed breakout |
| SMH | $448.65 | One third from $468.28 (-4.2%); **adds off** | Adds back on a close over **$457.79**, then $477.00 | Close under **$413.06**; a close under $436.10 puts it in play |
| XLC | $118.03 | Long full, avg $110.16 (+7.1%) | Target **$118.61**: a third off | Close under **$110.59** (200-day, raised Tue) |
| XLF | $56.10 | Flat | **Regular-session** close over **$56.03** in the top half of the range → core | Stop for the re-entry: under $54.05; a Monday close under $55.31 voids Thursday |
| XLI | $169.66 | Two thirds ($161.94, $166.44) | Regular-session close over **$171.32** on volume → last third | Second third off under **$165.88**; all off under $155.30 |
| XLB | $49.73 | Flat | Close over **$50.38** (200-day); restriction on new commodity longs stays | $47.55, then about $46.00 |
| XLE | $62.08 | Full, avg $60.10 (+3.3%) | Close over **$63.03** (50-day) reopens $69.56 | Close under **$59.62** |
| XLV | $181.48 | Flat | A second close over **$181.35** in a regular session → half; $184.62 → the rest | Stop for the re-entry: under $172.85; a Monday close under $180.30 voids Thursday |
| XLU | $43.69 | Full, avg $43.27 | Hold $43.33 on a retest; $44.29 next | Close under **$42.84** |
| XLP | $89.01 | Flat | One full-session close over **$89.05** | 200-day $83.90 |
| XLRE | $45.17 | Long from ~$43.04; **Ophelia half size** | Close over **$45.19** = new 52-week closing high; no adds at RSI 70 | Close under **$42.83** |
| XLY | $119.01 | Long from $117.40 | 52-week high $123.46 | Close under **$114.99** |

**Names with dated triggers or lines:**

| Ticker | Close | Event / Line | Read |
|---|---|---|---|
| **NVDA** | $141.83 | Bill signature; Megaspeed hearing Mon (Singapore); 200-day $197.56 | +0.4% after -4.6% and +4.4%; S&P's outlook is negative |
| **LRCX / AMAT** | $179.05 / $297.52 | Lowest closes since Dec 15; Lam reports Jan 27 (Yahoo) or Jan 21 (Finviz) | The bill's first sizing; Cecil's Lam third -22.2% |
| **TXN / ADI** | $293.69 / $359.32 | — | -2%; Cecil's place for new money, slowly |
| **VST** | $148.74 | 200-day **$147.00**; Amazon contract starts Jan 1 | +6.5%, all of it Monday; price not disclosed |
| **XOM** | $160.16 | 200-day **$156.09** | Cecil's starter |
| **SLB** | $47.03 | **$41.65** | Cecil sells on a close under |
| **GOOGL** | $292.91 | 50-day **$292.46** | Over it by 45 cents, first time since Oct 15 |
| **V / MA** | $447.41 / $685.49 | Report Jan 26 / Jan 28 | Two-year closing highs; 0.72 of XLF's 2.57 points |
| **KRE** | $61.54 | 52W intraday low **$59.42**; 20-day $63.72 | RSI 31.7; lagged XLF again |
| **TGT** | $157.95 | Lowest close since Nov 6 | -5.3% on no news; on Cecil's list |
| **GE** | $360.12 | Closing high **$380.64**; reports Jan 21 | +6.1%; the 777X engine fix is unfinished |
| **NEE** | $83.95 | Virginia SCC ruling by **Jan 11** (or Jan 15) | 13% of XLU and under its 200-day |
| **WELL** | $266.81 | Mean target $270.18; RSI 73.6 | A fifth of XLRE's week |
| **STZ / AZZ / RPM** | $133.89 / $126.09 / $102.34 | Jan 6 AMC / Jan 6 / Jan 5 BMO | STZ whisper $2.83 against a $2.72 street; first prints of the year |
| **UNH** | $350.35 | Now **Fri Jan 15** BMO (was Jan 12) | After the banks (JPM, WFC, MS, BLK Jan 14); Cecil -13.9% |
| **HYG** | $76.37 | 52W closing low **$75.95** | Rose with stocks this week |

**The Council book (week of Dec 21, provisional; the tracker scores it Monday).** Booked at Monday's opens: VICI 20.9% @ $23.47, TDG 19.9% @ $1,279.48, AMT 18.8% @ $197.35, HON 13.1% @ $227.04, NXPI 12.1% @ $271.895; 15.2% cash; all CORE with -5% stops. By a fresh Yahoo pull of the five names (not the tracker's numbers), Thursday closes: **AMT +3.5%** ($204.29, a 52-week closing high per the real-estate page), **HON +3.3%** ($234.48), **VICI +2.6%** ($24.09), **TDG +1.5%** ($1,298.29). **One CORE stop fired Tuesday Dec 22: NXPI traded to $257.68, through its $258.30 stop**, on the export-bill selloff; it opened that day at $260.99, above the stop, and closed Thursday at $267.52. Booked at the stop the book is about **+1.3%**, against **SPY +1.2%** from its $731.34 open. Held to Thursday without the stop it would have been about **+1.7%**: the stopped name finished above its stop for the third time in two weeks. `tracker.py --close` decides the scoring. **The fund lines from the Dec 21 report:** XLRE ($43.19), XLI ($155.81) and SMH ($413.06) all held; SMH's low was $436.88. About **27%** cash into Monday (15.2% uninvested plus 12.1% freed).

---

## 6. CROSS-SECTOR CONNECTIONS — The Hidden Wires

**Wire 1 — The export-bill wire, and the megacaps that cut it.** House 331–0, Senate unanimous → tool makers **-9%**, AMD -6.2%, Micron -5.7%, **SMH -4.67%** (tech, semis) → the same Tuesday, the AI-power names: **GEV -2.8%, ETN -2.3%, CAT -1.2%**, Primoris -2.0% (industrials) → Goldman -1.1% that day and the only large financial down on the week (financials) → NXPI through its stop in the Council's own book → Equinix and Digital Realty the laggards of a +2% real-estate week → Beijing promises "decisive countermeasures" and weighs rare-earth limits (semis) → Wednesday, Treasury extends the trade truce to July 10, 2027, which "doesn't cover export controls" → NVIDIA takes back its loss, the tool makers do not. **What kept it from the index: Apple +2.3%, Microsoft +3.2%, Meta +3.4%, Alphabet +3.7%, Amazon +3.7%.** XLK lost 0.4% with SMH down 4.7% because five non-chip names are 37% of the fund. Tech's wild card: "A statute is harder to trade around than a rule."

**Wire 2 — The rate chain that did not pull.** Bills higher at every auction, 5-year TIPS +35bp, **10-year 5.028%** → carry gaps widen to -225bp (XLU), -262bp (XLP), -173bp (XLRE) → and the bond proxies rose anyway: Southern, Duke, ConEd and WEC +2.7–2.9%, Realty Income +3.1% back over its 200-day, Welltower, American Tower and Crown Castle at 52-week closing highs → Verizon at a new high with its cushion over the 10-year cut to 50bp; Cecil trims (comm services) → real estate's Ophelia cuts to half size at the high → Freddie 7.21%, **new home sales 0.562M** (calendar) → ITB a 52-week closing low Monday, then KB Home misses and **rises 2.3%** (earnings) → Martin Marietta at its highest close since July, Vulcan and CRH +3% (materials) → KRE +1.35% with an RSI of 31.7, WaFd a 52-week closing low Monday (financials) → TLT its lowest since Nov 17. **The links that broke on this chain in mid-December held this week, on about half the volume.**

**Wire 3 — Power is scarce, and only the buyer with cash signed.** Amazon takes all **1,872 MW of Beaver Valley for 20 years** (Vistra 8-K) → Vistra +6.5% (utilities) → PJM's 2029/30 auction clears at the **$337.83 cap, about 16,300 MW short** → Constellation holds its 21% → but GE Vernova and Eaton are flat on the week (industrials), SoftBank puts its AI data-center IPO on hold "amid funding questions" (tech, industrials), and Loudoun County's application pause is the live item for the data-center landlords, with no lease found (real estate) → Amazon, the buyer, +3.7% to a four-month high and 0.8 of XLY's points (discretionary) → natural gas -3.6% regardless. The contract is real revenue at an undisclosed price; the financing question for everyone who is not Amazon is where last week left it.

**Wire 4 — The consumer split, and who is carrying which fund.** Confidence **-10.2 to 92.2**, surveyed through the Dec 16 low (discretionary, calendar) → the same day Mastercard: holiday sales **+5.7%**, e-commerce +13.7%, in-store +2.9%; Visa's inflation-adjusted count +1.7% → **Visa +4.5%, Mastercard +4.7%**, 0.72 of XLF's 2.57 points (financials) → **Amazon** 0.8 of XLY's 1.4 → Walmart +2.4% while **Target -5.3%** on nothing and staples trail the index after "the kind of print that normally sends money to staples" → Disney: a $365M opening and $1B in six days (comm services) → GM and Ford +7% with no dated cause; Nike and Lululemon bounce off lows. "One of them is wrong about January": retail sales Jan 15, confidence Jan 26, the card networks Jan 26–28.

**Wire 5 — The Hormuz round trip (energy desk's numbers; this page's oil row is stale).** Tanker strikes reach Basra, Iran claims four more tankers → Brent **$93.90** Tuesday → the President says he has no immediate plan to act → February WTI ends **+$0.24** → and **XLE +3.38%** anyway, producers leading (COP, CVX, EOG, OXY +4–5%) → heating oil -4.9%, the diesel margin down about $7, refiners trail; crude inventories build with refineries at 98% → diesel under $5 for the first time since July → **UPS +4.8%, FedEx +3.4%, the rails +2.9%** (industrials) → XLE's correlation to SPY 0.549, from 0.140 two weeks ago → gold did not bid. Energy's own caution: "If January's volume does not confirm the move, the gap between the stocks and the barrel closes from the stock side."

**Wire 6 — The China deals wire.** In the week Congress voted without a dissent to restrict chips → **AbbVie licensed an obesity drug from China's Raynovent for about $2.2B** and the WSJ wrote that U.S. drugmakers "can't quit China deals" (healthcare) → Viking, the name the market expected to be bought, **-21%**; XBI -0.8% in a +1.9% week for XLV → industrials took the truce extension as "tariff calm for exporters, with a new source of retaliation risk" → China extended rubber anti-dumping duties (materials) → the dollar held over 106. Two industries, opposite directions of trade, one counterparty.

---

## 7. SECTOR CONTRADICTIONS — Where the Wikis Disagree

### A. Truth Layer — facts.json against the sector pages

facts.json wins on every row; the sector pages' numbers are recorded here, not restated elsewhere.

| Item | facts.json | Sector-page variant | Why they differ |
|---|---|---|---|
| Sector week changes | XLK **-0.42%**, XLF **+2.17%**, XLV **+1.93%**, XLI **+2.22%**, XLY **+1.14%**, XLP **-0.15%**, XLB **+1.57%**, XLRE **+1.96%**, XLU **+1.68%**, XLE **+3.38%**, XLC **+3.54%**, SMH **-4.67%** | -0.27%, +2.57%, +2.34%, +2.55%, +1.37%, **+0.86%**, +2.41%, +2.96%, +2.51%, +4.07%, +3.88% (Grid pages); SMH -4.4% (tech) | Eleven SPDR funds went ex-dividend Dec 21; the Grid pages measure against dividend-adjusted Dec 18 closes, facts.json is price only. **Staples is down on one basis and up on the other.** Closes agree to the cent |
| 10-year | **5.028%** (^TNX) | 5.04% (Grid A, Treasury par); 5.03% (Grids B, C) | Par curve vs ^TNX; rounding |
| 3-month, 10Y–3M | **4.33%**, **+70** | 4.46%, +58 (tech, financials: par) | ~13bp basis gap, as every week |
| 2-year, 10Y–2Y | **4.85%** (FRED, Tue 12/22), **+18** | 4.85% Thu par, **+19** (Grid A); +17 same-day Tuesday (Canary's own note) | Mixed-day pairing in facts.json. Utilities: 2Y "not returned" |
| WTI | **$81.25 ⚠️ STALE** (CLF27, Dec 18; expired) | $80.93 (CL=F / February, Dec 24 bar: ten pages); "about -0.4%" (materials, staples, tech: CL=F against the January settle) vs "+$0.24" (energy, same contract) | The feed wrote no file. The -0.4% compares two different contracts; energy's +$0.24 is the like-for-like |
| Gold | **$3,659.10 ⚠️ STALE** (GCZ26, Dec 18) | $3,646.70, "about -0.3%" (materials) / "-0.8%" (tech) / "-0.85% to ~$3,647" (semis, calendar) | Same GC=F bar against three different bases; none is a settlement |
| Copper | **$5.455** | $5.45 (Grid pages) | Agree |
| HYG / LQD | **$76.37 / $103.04** | +0.4% / -0.2% (Grid A); +0.43% / -0.16% (Canary) | Agree this week |
| HY OAS | — (not in facts.json) | **355, HY–IG 259** (Canary, FRED Wed 12/23) vs "not re-sourced" (tech, financials, industrials) | Grid A still has no spread; Canary now does, with the Dec 11–18 backfill (peak 288) |
| SPY averages | — | 200-day **$737.04**, 50-day $738.61 (Canary, calendar; unadjusted) vs $732.85 / $736.45 (discretionary; adjusted) | Adjusted vs unadjusted bars |
| QQQ / Dow week | — | QQQ +0.6% (tech) vs +0.43% (semis); Dow +1.95% (semis, calendar: the index) | Adjusted vs price; index vs DIA (+1.86% on this run's pull) |

### B. Same factor, opposite reads

1. **The 10-year over 5.00% all week: the flag of the week, or irrelevant?** Calendar: "🚨 RE-RAISED ... rate-sensitive sectors reduced." Real estate's Ophelia: half size "even at the high." Against them: utilities rose 2.5% and its Marky bought twice ("this was not a rate bid"); real estate rose to two cents from a 52-week high; healthcare "rose with yields, not against them"; staples' carry gap widened and sixteen of twenty names rose. **Nine funds on price, ten on the pages' own basis, rose with the factor that re-raised the calendar's flag.**
2. **Does a 1:00 PM close count?** Financials' Marky: no ("a third of normal volume ... I stay flat one more day"). Healthcare's: "one, with an asterisk." Staples': "not a signal." **Utilities' Marky: yes**, and added to full at Thursday's close over the 200-day. Canary upgraded breadth on the same close and kept its verdict. Ophelia would not take SPY's.
3. **Is growth slowing?** Calendar: durables -1.6%, GDPNow 0.8%, "cyclicals and manufacturing: lean, and leaner." Industrials: +2.2% with sixteen of eighteen up, its Ophelia answering her own question ("Is the price justified by the data? No, not by this week's") and still lifting aerospace, defense and transports. Materials: a broad bounce that "was not a commodity story."
4. **The consumer.** Calendar and discretionary: weight the spending. Financials' wild card: the spending may be pulled forward or on credit. Staples: a ten-point confidence drop brought no bid. The surveys themselves disagree (Michigan 56.4, a ten-month high; Conference Board 92.2).
5. **Broadening, or leadership being sold?** Canary's Ophelia states both and picks neither. Canary's Marky has both his turn conditions. The verdict stays HIGH CAUTION, and **Canary's own Council Read is carried from last week with last week's numbers**, by its own note.
6. **AI power.** Utilities: "Trigger met," scarcity priced at the cap. Industrials: "Power and electrical stays cautious ... financing is unsettled." Real estate: no lease, a county pause. Tech: "Funding questions are back at the edges."
7. **Oil.** Energy: the stocks kept a spike the barrel gave back. Canary: geopolitics "green on a stale number." The calendar: oil flag cleared.
8. **Housing.** The calendar hardened its flag on new home sales. **Real estate's page does not mention new home sales**, for a second week running on a housing print. Materials saw aggregates rise 3–4% "with the 10Y still over 5%" and found no cause.

### C. Counts, bases and dates the pages differ on

- **Funds over their averages.** Sector pages (adjusted bars): seven over the 50-day, eight over the 200-day. **Canary (unadjusted): five of twelve over the 50-day**, with XLF 13 cents **under** and XLV 55 cents **under** where their own pages have them 7 and 13 cents **over**; and XLU 31 cents **under** its 200-day where the utilities page has it 36 cents **over**, the level utilities' Marky bought on. The README breadth table uses the sector pages, as the rule says.
- **Freddie Mac's mortgage rate.** 7.15% carried, "the Dec 24 survey was not found" (discretionary, materials, real estate) vs **7.21%** (calendar). MBA 7.30% (financials, industrials).
- **Holiday sales.** +5.7% Mastercard (Grid B); "strongest since 2022" and Visa +5% (financials); Visa's inflation-adjusted +1.7% (discretionary). Same season, three sizes.
- **Report dates.** Lam Jan 27 (tech, Yahoo) vs Jan 21 (semis, Finviz). NVIDIA Feb 24 vs Feb 17 vs Feb 16. AMD Feb 2 vs Feb 3. Intel Jan 28 vs Jan 29. Micron Mar 24 vs Mar 17. **UNH is Jan 15, confirmed** (earnings; healthcare agrees).
- **NVIDIA's multiple:** 8.5x forward (tech) vs 15.2x trailing (semis).
- **Netflix +6.6%:** "no cause found" (comm services) vs headlines citing a Warner Bros. Discovery setback (earnings, not read).
- **Edison's first Eaton trial:** Jan 25 (carried) vs **Mar 8** (Daily Journal); the utilities page now shows both.
- **Medicare negotiation cycle 3:** 13 drugs on the healthcare page, 15 in search coverage; not reconciled.
- **Core PCE consensus:** in line at 3.4% (all pages); last week's calendar and this page carried 3.3%, so last week's "hot" line was the consensus by release day.
- **The calendar's "Full Year Reference" block is out of date** inside a fresh page (it gives the next FOMC as Oct 27–28 and the next CPI as Oct 14). The live dates are in its Gauntlet: FOMC Jan 27.
- **Corrections the pages made to last week:** HY–IG peaked at **288** on Dec 15, not the carried 279 (Canary); January WTI settled $81.25, so that week was +$4.05, not +$4.40 (energy); gold that week was -1.7% (materials); PJM's 2029/30 results exist (utilities); the semis page's "stalled" chip curbs passed 331–0.
- **1-year returns:** XLK +15.4% (tech, 252 sessions, adjusted) vs +14.5% (this run's 52-week price pull); XLE +43.6% vs +39.9%; XLV +19.0% vs +16.5%; XLU +5.0% vs +2.1%. The README scorecard uses the price pull, since the feed's 52-week column is as of Dec 18.

---

## 8. MACRO CALENDAR IMPACT — Three Auctions, Then the Minutes

**What this week's data did to the posture.** It took the comfortable half out of last week's story. A week ago the consumer was firm and housing was the only thing breaking. This week new home sales fell 11%, durable goods fell 1.6%, the Atlanta Fed halved its quarter to **0.8%**, and confidence had its biggest drop in five years, while core PCE sat at a three-year high and the 10-year closed over **5.00%** four times. Six triggers hit: **the 3-month bill over 4.30%, confidence under 95, core PCE at 3.4% Y/Y, new home sales under 0.64M, GDPNow under 1.0%, and a weekly 10-year close over 5.00%.** Flags: **three, "the same count with a worse mix."** Last week's three included a technical VIX carry; this week's are rates, housing and jobs, "and the rates flag is the one that drives the other two." The calendar's own note: there is no growth threshold on its table, and GDPNow under 1.0% for two updates running would be a candidate, "a suggestion, not a rule." That is the owner's call.

**Next week's gauntlet** (no CPI, NFP or FOMC decision; closed Friday Jan 1):
- **Mon Dec 28:** Advance goods trade (cons -$145.8B; wider than -$150B = more Q4 drag). **2-year auction** 11:30 AM (prior 4.700%), **5-year** 1:00 PM (prior 4.719%; over 4.90% = no buyers). Dallas Fed.
- **Tue Dec 29:** **Case-Shiller** (cons 2.4% Y/Y; under 2.0% = prices join the break) and FHFA (cons -0.1%), with the housing miss streak at six. **7-year auction** 1:00 PM (prior 4.708%; 5.00% or over = the belly joins).
- **Wed Dec 30 (🔴 Critical):** Chicago PMI 9:45 AM (cons 56.6; under 52 = factories join durables). **FOMC minutes 2:00 PM** (a 10-year close over 5.10% = January and more; back under 5.00% = doubt). EIA crude.
- **Thu Dec 31:** Claims (cons 185K; over 215K = layoffs). Freddie Mac's rate. A full session, per the standard schedule.
- **Fri Jan 1:** Closed. Medicare's GLOBE model and the Vistra–Amazon contract both start.
- **Beyond:** ISM Manufacturing and GDPNow **Mon Jan 4**; RPM Jan 5; STZ, AZZ, Cal-Maine and Jefferies Jan 6; December payrolls expected **Fri Jan 8**; Virginia rules on NextEra–Dominion by Jan 11; **banks Jan 14, UNH and BAC Jan 15**, with retail sales the same morning; ASML and TSMC Jan 14–15; D.R. Horton Jan 19; the tool makers Jan 21–28; **FOMC Jan 27**. Undated: the export bill's signature; the Gran Tierra and Comstock deal closes.

**How it hits the Council's posture.** The risk is ordered, not scattered: two days of supply, then the minutes, in the thinnest trading of the year. **If the notes tail and the minutes read hawkish,** the 10-year heads for 5.10% and then the 5.25% line; that hits the positions the desks added this week on holiday volume first (XLU with a stop 85 cents away, XLRE at RSI 70, the bond proxies generally), ends Ophelia's duration position on a weekly close over 5.25%, and leaves the chip thirds alone only because they already fell. **If the auctions clear and the minutes show doubt,** a weekly close under 5.00% clears the rates flag, puts real estate back to normal size and Ophelia's first slice on, and the three flat funds are cents from their lines. **Either way** Tuesday's home prices test the one live bias on the calendar, and nothing reports until RPM on Jan 5.

**The posture into Monday.** Bills first at **4.33%**. Cash: hold; the slice goes on with a weekly 10-year close under 5.00% and SPY still over **$737.04**. Duration: no adds, cut on a weekly close over 5.25%. Equities: Marky long XLC, XLE, XLU, XLRE and XLY (full), two thirds of XLI, a third each of XLK and SMH with the SMH adds off; XLF, XLV and XLP one regular-session close from re-entry; XLB flat under its 200-day. Real estate at half size by Ophelia's rule. Housing-linked risk "reduced, and lower." Cyclicals "lean, and leaner," against industrials' own upgrade. Consumer neutral "with a watch on it." Energy neutral. AI-capex and chips underweight with the export bill unsigned. Materials restricted while the dollar sits over 101. The Council's own book comes in with one of five names stopped and about 27% in cash: the question for Monday's scan is whether Thursday's closes count, and by Wednesday afternoon the bond market will have answered.

---

*Last updated by Saturday Research Crew: 2026-12-26 (Synthesis Agent, single-agent sequential run, on schedule from 20:28 ET; STEP 0a input guard: checks 2, 4 and 5 passed at first look, checks 1 and 3 failed (market_state as_of 2026-12-18; WTI and gold stale) and still failed after the full 90-minute wait, so this page is published PARTIAL with the stale inputs named at the top; holiday week, market data as of Thu 2026-12-24 closes, markets closed Fri 2026-12-25)*
*Next update: Every Saturday 8:26 PM ET*
*Data sources: macro/facts.json (canonical macro, generated 2026-12-26; WTI and gold stale as of 2026-12-18), data/market_state.json (as_of 2026-12-18, read for the guard only; not used for this week's levels), the fifteen wikis in wiki/, a Yahoo pull of Dec 24 closes for QQQ, DIA, IWM, the twelve sector funds' 52-week price changes and the Council book's five names and SPY (Dec 21–24 daily bars) for the provisional mark; Council book entries and stops from portfolio/current.yaml and the 2026-12-21 cron.log booking line*
