# Weekly Council Synthesis — Week Ending Friday, December 18, 2026

> ✅ **DATA FRESHNESS (STEP 0a INPUT GUARD, then STEP 0, both checked first). ALL FIVE GUARD CHECKS PASSED AT FIRST LOOK; NO WAIT. ALL FIFTEEN WIKIS ARE FRESH AND THE TRUTH LAYER IS CURRENT. THIS JOB RAN LATE: scheduled Saturday 2026-12-19 20:26 ET; that session was interrupted before it wrote a START line or any file, and the job ran Sunday 2026-12-20 from ~22:10 ET. Every upstream job had finished on time Saturday, so nothing here was read early.**
>
> - **Input guard.** (1) `data/market_state.json` as_of **2026-12-18**, the week's last session (five full sessions). (2) `macro/facts.json` generated **2026-12-19** (Canary Watch, commit a60875f). (3) No `stale: true` on WTI or gold: both are the feed's Dec 18 contract settlements (CLF27 **$81.25**, GCZ26 **$3,659.10**). (4) All fifteen wikis stamped on or after Dec 18. (5) `logs/cron.log` shows a START and an END for Grids A, B and C (Friday night), the feed builder (Sat 09:26–09:27), Semis + Economic Calendar (18:40–18:46), Earnings Surveillance (19:15–19:25) and Canary Watch (19:50–19:54); nothing was in flight.
> - **Fresh, stamped 2026-12-18 (Friday-night runs, Friday bars):** tech, financials, healthcare, industrials (Grid A); consumer-discretionary, consumer-staples, materials, real-estate (Grid B); utilities, energy, communication-services (Grid C). **Fresh, stamped 2026-12-19:** semiconductors, economic-calendar, earnings-surveillance, canary-watch. **No wiki is over the 7-day line. No stale page.**
> - **Every macro number below equals facts.json:** 10Y **4.979%**, 5Y **4.818%**, 2Y **4.81%**, 3M **4.29%**, 10Y–2Y **+17**, 10Y–3M **+69**, VIX **17.39**, SPY **$727.39**, DXY **106.29**, EUR/USD 1.0731, USD/JPY 161.50, WTI **$81.25** (CLF27), gold **$3,659.10** (GCZ26), copper **$5.383**, BTC **$45,703**, HYG **$76.04**, LQD **$103.20**, fed funds **4.00–4.25%** (hiked Dec 9), stance **Hike**. All twelve sector ETF closes and week changes on the sector pages match facts.json to the cent.
> - **⚠️ One gap inside a fresh page: credit.** facts.json carries no spread, and Canary Watch could not read FRED this week: **HY OAS 376, IG 97, HY–IG 279 and EM 194 are Thursday Dec 10 prints, eight days old at the close.** They are quoted below only with that label. Live: CCC OAS **1,354** (Thu Dec 17) and the HYG / LQD closes. Canary's downgrade to HIGH CAUTION rests on volatility, not on credit it could not see.
> - **Fields to read twice.** The **2Y (4.81%) is FRED's Thursday Dec 17 print**; Friday's Treasury par 2-year is also 4.81%, so **+17** holds on both bases this week. **SPY's week is +3.13% on price** and +3.47% with Friday's $2.337 dividend; Grids B and C quote the second. **WTI, gold, copper and DXY** on the Grid A/B/C pages are Friday-evening reads, and CL=F had rolled to February; facts.json carries the settlements. Section 7 has every variant.

---

## 1. CECIL'S SYNTHESIS — Fundamentalist Lens

**The week's valuation story: the market paid for an answer, not for a balance sheet.** Oracle grew revenue **38%** to $22.1B, earned **$2.04 vs about $1.89**, burned **$24.4B** of free cash flow, saw its backlog slip $26B, and said a $20B raise funds the build-out through FY2030. It rose **24.0%**, the best week of the fifty tracked names. Tech's Cecil: *"It passed the income statement and failed the cash-flow statement in the same release. The market chose the first."* Jabil raised its full-year EPS guide 27% and rose 21% in a day (alert #280). **Micron had a record quarter, sold out its 2027 HBM, and fell 6.2%** because it said financing, export rules and weak consumers will take a single-digit share off memory demand in 2027–28. Semis' Cecil: *"Ten times earnings was the middle, not the peak, but the second derivative has turned."* Across Finviz's 13 $10B+ reporters, 10 beat and the average day was +1.6%, about zero without Jabil. Guidance paid; a beat alone did not (MU, HEI, ACN, FDS all beat and fell).

**The other half: shrinking top lines got no mercy.** Nike's revenue fell 11% (Greater China -29%) and it closed at a 13-year low. Pfizer put a **$5B** patent cliff into its 2027 guide (-7.3%). Bristol lost milvexian, the drug meant to bridge its own cliff (-8.2%). Lennar earned $0.79 against $1.41 with orders down 20% (-15.7%). General Mills beat on tax, missed on sales, and sits at a 52-week low.

**Value against traps, across the Grid.**
- **Cheap and acted on:** **Prologis**, back over its 50-day at $128.86, 17.5% under target: Cecil **adds**, his only add on the Grid. **Comcast** starter **filled Thursday at $25.54** (7.5x, 5.2%), now +4.2%.
- **Cheap and on the list:** **ETN 20.5x**, first in industrials, not started at Tuesday's $306.34 and not chased at $335. **Exxon 12.7x**, not bought under its 200-day ($155.86). **SRE 14.2x**, 24.5% to target. **Avista 12.8x and 5.5%**, RSI 27.5. **GIS 9.8x and a 7.9% yield**, waiting on January's cost read. **Sysco 14.6x.** **Booking 12.5x**, 40% under target. **Home Depot 21x**, "getting interesting as housing stays awful." **TXN**, over both averages, 2.1%.
- **Cheap and trapped:** **Nucor 11.0x** guided 16% over Q3 "and I couldn't buy it" (DXY restriction); **CRH 14.8x**, 40% under target, same rule. **Pfizer 8.8x, BMY 8.2x**: "cheap for reasons that showed up this week." **Citi 8.4x, BAC 9.0x**: the WSJ's $1B Russian-scheme account "keeps it off." **Nike 23x** at a 13-year low "isn't cheap until sales stop falling." **NVIDIA 8.5x forward / 14.8x trailing**: a pass until the fines are sized.
- **Priced, not chased:** **Tesla 182x** after +12.7%. **GEV 30.9x** after +19.4%: "a momentum name now." **Broadcom 12.7x**, 6% over its 200-day. Charter 9% over target; Berkshire, AppLovin, Cisco and Palo Alto over theirs; Verizon and Edison at theirs.

**Dividend-yield spreads that matter.** The 10-year at **4.979%** and the bill at **4.29%** set the bar. Every carry gap *widened*: **XLU 2.78% → -220bp** (from -210), **XLP 2.41% → -257bp** (from -247), **XLRE 3.30% → -168bp** (from -158). What competes with bills: **GIS 7.9%**, **Altria and Edison 5.9%**, **Verizon 5.8% (about 85bp over the 10-year)**, **Realty Income 5.6%**, **Avista 5.5%**, **Comcast and Ford 5.2%**, **KMB and Campbell's 5.0%**, **CCI 4.8%**. Bills still beat every sector ETF yield on the Grid.

**His book, marked by the pages.** Up: **VZ +20.3%** (trim a third over $50.66), **GE +18.8%**, **TMUS +12.6%**, **LMT third +6.0%**, **DTE +5.0%**, **CMCSA +4.2%**, **O 3.7% in the money**, **PPG 8% over basis**. Down: **UNH -14.7%**, **SLB -14.5%** (held Tuesday's test; sold on a close under $41.65), **LRCX third -14.3%**, **NFLX half -13.5%**, **ELV -11.7%**, **VST -8.0%** (from -17.5%), **EOG -6.0%**, **CVS -5.8%**, **AXP** 5.4% under its 200-day add line after a new low Wednesday. Two actions in a week the index rose 3%; everything else waits.

---

## 2. MARKY'S SYNTHESIS — Technician Lens

**A lower low, then the best three days since April 2025.** SPY closed **$727.39, +3.13%**: $697.43 Monday, **$688.57 Tuesday** (the low), then $696.15, **$719.14 Thursday (+3.30%)**, $727.39. Down 2.4% in two days, up 5.6% in three. It is still **1.2% under its 200-day ($735.89)**, 2.0% under its 50-day ($742.00) and 6.6% under its 52-week closing high.

**Breadth barely moved.** S&P members over their 50-day: 35.0 / **26.2** / 28.0 / 34.4 / **41.7%**, under Canary's 40% red line on four of five closes and only 1.3 points better than a week ago; over the 200-day exactly **50.0%**. Five new highs Friday. RSP rose 1.48%, less than half of SPY. Canary's Marky: *"SPY added 3.13% and the share of members above the 50-day added 1.3 points. That is the whole story."*

**Volatility unwound faster than it built.** VIX **24.61 / 25.40 / 23.77 / 20.38 / 17.39**, the first close under 20 since Dec 3; VIX/VIX3M **0.857**, the steepest contango since Oct 13; equity put/call **0.52**. Protection was dropped in three sessions, into a holiday week.

**The desks' trades.** Three exits, five entries:
- **Out:** **XLF** core at Monday's $53.66 close under the 200-day (Tuesday confirmed at $52.81 on 1.8x volume). **XLP** half at Monday's **$89.05**, four cents under the 50-day (+$7.35 from $81.70). **XLY** in Monday $115.43, out Tuesday $113.66 (-$1.77).
- **In:** **XLK** one third at Thursday's **$165.48** (over $160.69, at 99% of its range, on volume over the 20-day: "all three conditions"). **SMH** one third at **$468.28** (over $440.79 on 14.6M vs 11.4M). **XLE** a half at **$60.05**, back over its 200-day by 16 cents. **XLY** again Friday at **$117.67**, over all three averages.

Net: **long XLC (full), XLY, XLRE, XLE (half), XLK, SMH and XLI (a third each); flat XLF, XLB, XLV, XLU, XLP.** Seven funds long, from five; every defensive fund is now flat.

**The pattern across the Grid is Tuesday's low and Thursday's gap.** XLF, XLI, XLV, XLE, XLB and XLP all made their lowest closes in one to nine months on Tuesday or Wednesday; NVIDIA, Alphabet, BofA, Eaton, Boeing and Uber set 52-week or multi-year closing lows the same two days. Thursday reversed it on volume in chips only. **Friday's volume is not evidence:** a record $7.6T of options expired. Financials' Marky refuses to count XLF's close back over its 200-day for that reason; energy's Marky counts XLE's, at half size.

**Levels that matter (Friday closes).** XLK: **$172.93** 200-day (add), $160.69 (failed breakout below it). SMH: gap **$436.10–447.86**, resistance **$486.75–487.74**. XLF: **$56.18** 50-day, $54.14 200-day. XLI: **$166.44** 50-day (two closes), $162 warning. XLE: **$59.89** 200-day, $58.75 stop. XLU: **$43.04** 50-day, seven cents away. XLV: **$181.40** 50-day, $173.55 floor. XLP: **$89.59**. XLRE: **$43.19**. XLY: **$115.16**. XLC: $112.21 support, **$119.00** target.

**Correlations rose together.** Ten of twelve moved up: XLK **0.959**, XLI 0.930, SMH 0.910, XLY 0.896, **XLF 0.851** (from 0.762), XLU 0.616 (0.518), **XLE 0.342** (0.140), **XLP 0.146** (0.022). No flip; the staples flip Canary was watching did not happen. Sector picks diversify less than they did a week ago.

---

## 3. OPHELIA'S SYNTHESIS — Macro Lens

**The regime, in the calendar's words: "a firm consumer, a breaking housing market, sticky pipeline prices, and a Fed that's likely to hike into it."** Last week's thesis was cooling inflation and weakening growth. This week contradicted the first, and split the second.

**Inflation turned up at the pipeline.** Core PPI **+0.4%** against +0.2%; import prices **+0.8%** against -0.4%, with the dollar at a one-year high. Expectations stayed calm (UMich one-year 3.5%). The 10-year breakeven rose to 2.14%, the real 10-year to about 2.84%. Citi has Wednesday's core PCE at 3.4% Y/Y against a 3.3% consensus.

**The Fed leaned in.** Musalem: "a few more" hikes. **Williams: AI spending is lifting prices and implies "somewhat higher" rates.** January is about **85%** priced (FedWatch via CNBC, second-hand). Bowman was the lone dove; Hassett said the Fed may be "overplaying" its hand. Fed funds stay **4.00–4.25%**.

**Growth split in two.** The consumer: retail control **+0.7%**, claims **181K**, UMich **56.4**, a 10-month high. Housing: **starts and permits both 1.191M** (permits the lowest since April 2020), pending sales -0.6% and -18.8% on the year, NAHB 24, LEI -0.5%. **Five straight housing releases under consensus**: the calendar's one live bias for Monday. Factories disagree (Empire 15.9, Philly 2.3, production -0.1%). GDPNow ended where it began, **1.5%**.

**Bonds gave back the rally.** The 10-year rose **9.6bp to 4.979%**, 2.1bp under the 5.00% line, all of it after Tuesday; the bill made a 52-week closing high at **4.29%**; the curve steepened a little (**10Y–2Y +17, 10Y–3M +69**). TLT -1.76%. Ophelia finished her duration add at 4.883% and is 9.6bp underwater: "hold, don't add."

**Almost nothing else confirmed the rally.** DXY **106.29**, a 52-week closing high of 106.62 Wednesday. **HYG -0.11%** to $76.04, nine cents over its 52-week closing low. Bitcoin -2.6% to **$45,703**. Copper **$5.383** after a one-year closing low Wednesday. Gold **$3,659.10 (-1.7%)** in a week of reported attacks on Hormuz shipping. Long-term TIC flows were **-$13.7B** against +$164B expected.

**Oil got its premium back.** WTI **$81.25 (+5.2%)** on reported Iranian attacks on merchant ships (secondary outlets; no primary-wire vessel count); February Brent about $90. Natural gas round-tripped, about -10%.

**The rotation story: out of shelter, into chips.** Nine of twelve funds rose, but **only SMH (+10.21%) and XLK (+7.82%) beat SPY**. The three that fell were materials (-1.81%), healthcare (-0.79%) and staples (-0.16%); inside utilities and real estate the bond proxies fell while the AI-linked names carried the funds. Five sector trigger issues (#274–#278). Canary moved **ELEVATED → HIGH CAUTION** on volatility alone: one strict criterion met (VIX over 20 Monday to Thursday), HY–IG untested. Calendar flags: **three, up from two** (Housing raised; VIX > 22 carried on the rule; NFP carried). Ophelia: *"I raised cash a week too early and I'll say so. But I won't chase a squeeze into a holiday with PCE in the middle of it."*

---

## 4. CONSENSUS SYNTHESIS

**Where all three agree.**
1. **It was a chip-led squeeze off a new low, not yet a turn.** Marky's own entries are thirds and halves with stops 5–12% away; Canary's Marky wants SPY over **$735.89** and more than two sectors leading; Ophelia calls it a squeeze; Cecil will not chase Oracle, Broadcom, GEV or Tesla. UBS's short-covering note sits on three pages.
2. **The 10-year at 5.00% is the gate.** It is the calendar's "likeliest flag to go up," real estate's leash, utilities' and staples' bear case, and tech's condition for a second third.
3. **The shelters lag both ways.** Healthcare trailed SPY by 4.3 points, staples by 3.3; every defensive Marky position is closed. Two weeks ago they fell with the market; this week they did not rise with it.
4. **Housing is where policy is biting.** Calendar flag, two builder alerts in two weeks, HD and LOW down 4% twice, aggregates and paint down 3–5%.
5. **Bills first**, at 4.29%.

**Where they disagree.**
- **Is the AI funding question answered?** Tech and semis: Oracle "answered for itself." Industrials: "no new answer on who finances the projects ... a doubled dividend is not a financed data center." Real estate and utilities: EQIX, DLR and CEG ran on the tape, with no lease or contract found. Williams turned AI capex into a reason to hike.
- **Trend vs macro.** Marky's sector desks are long seven funds; Ophelia holds last week's cash and puts a first slice back only over the 200-day with the 10-year under 5.00%.
- **Value vs rule.** Cecil was right on steel (Nucor guided up 16%) and locked out by the dollar restriction; Ophelia: "That's the cost of a rule; I'll take it."
- **Cyclicals.** Industrials' Ophelia lifts machinery to neutral on Barclays and Philly's capex index; the calendar's Ophelia keeps cyclicals and manufacturing lean.

**The single biggest risk: a hot core PCE on Wednesday into a market that just took its hedges off.** Core at **+0.3% or 3.4% Y/Y** puts the 10-year through 5.00% (the rates flag re-raises on the weekly close), fully prices January, and lands on one-trade leadership, breadth 1.7 points from red, equity put/call at 0.52, a half-day Thursday, and a credit board nobody has read since Dec 10.

**The single biggest opportunity: the rally broadening.** If PCE comes in at +0.2% or less and SPY closes over **$735.89** with the 10-year under 5.00%, Ophelia's first slice goes back on and the laggards are cents from their lines: XLU seven cents under its 50-day, XLP 45, XLI 46, XLF $1.27. The names the desks already want are still marked down: TXN, MSFT at 18.7x back over its 200-day, Prologis, regulated utilities at 14–18x that fell in a rally week, GIS at 9.8x.

**Cash posture.** Hold; do not chase and do not raise more. The Council's own book took two CORE stops on Tuesday (section 5) and comes into the week with about **51%** in cash (17.8% uninvested plus 33.1% freed) unless Monday's scan redeploys it.

---

## 5. MONDAY WATCHLIST

*All fifteen wikis fresh. Levels are Friday Dec 18 closes from the sector pages; macro from facts.json. Holiday week: early close Thursday (1:00 PM ET), closed Friday. Arena: week of Dec 21 is open on #273.*

**Macro gates (these outrank every ticker line):**

| Gate | Level now | Trigger | Action |
|---|---|---|---|
| **Credit prints, Mon** | HY–IG **279** ⚠️ STALE (Thu 12/10); CCC 1,354 (Thu 12/17) | The missing prints from Dec 11 on: **over 300** / under 250 | Wider than 279 reverses Canary's downgrade; over 300 is Cecil's "louder"; under 250 changes his mind |
| **3M bill auction, Mon** | 3M **4.29%**; last auction 4.280% | **Over 4.30%** | Bills fully pricing January |
| **Confidence + 20Y auction, Tue** | cons 101.6; 20Y prior 5.459% | Confidence **< 95**; 20Y **> 5.50%** | The consumer joins housing / the long end leads the 10-year through 5.00% |
| **KB Home, Tue AMC** | $39.52; whisper $1.15 under the $1.19–1.21 street | Orders, impairments, 2027 guide | Third builder after TOL (#268) and LEN (#280) |
| **Core PCE, GDP, durables, new home sales, Wed** | cons core **+0.2%, 3.3% Y/Y**; GDP 4.3%; new homes 0.66M | Core **≥ +0.3% or ≥ 3.4%** / **≤ +0.1%**; new homes **< 0.64M**; GDPNow **< 1.0%** | Hot: January fully priced, 10Y over 5.00%. Cool: January under 70%. Housing flag hardens. The only 🔴 day |
| **Claims, Thu (half day)** | cons 190K; last 181K | **> 215K**; continuing > 1.75M | Layoffs join the growth scare |
| **10-year** | **4.979%** | Weekly close **over 5.00%** | Rates flag re-raises; real estate to half size; Ophelia stops defending duration |
| **SPY** | **$727.39**; 200-day **$735.89** | Close over $735.89 with the 10Y under 5.00% | Ophelia's first slice of cash goes back |
| **VIX** | **17.39** | Every close under 22 this week | Clears the VIX flag; one close over 22 restarts the count |
| **Breadth** | S&P **41.7%** over the 50-day | Under **40%** / over **50%** | Red again / Marky's turn condition |
| **DXY** | **106.29**; 52W closing high 106.62 | Through **107** | Materials restriction holds until a weekly close under 99 |
| **WTI** | **$81.25** (CLF27; January expires about Dec 21, read February after) | Hormuz headlines either way | The premium left and returned in two weeks; oil flag clear under $100 |

**Sector funds (Marky's rules, from each page):**

| Fund | Close | Position | Add / Entry | Stop / Warning |
|---|---|---|---|---|
| XLK | $168.27 | One third from $165.48 | Close over **$172.93** (200-day) on volume over 15.1M → second third | Close under **$148.09**; back under $160.69 = failed breakout |
| SMH | $470.61 | One third from $468.28 | Close over **$487.74** on volume | Close under **$413.06**; a close under $447.86 = no adds |
| XLC | $113.99 | Long full, avg $110.52 | Target **$119.00** | **$104.85**; raised to under the 200-day ($110.93) on a close over $116 |
| XLF | $54.91 | Flat (core out Mon) | Full-session close over **$56.18** in the top half | Under $54.14, then $52.81 |
| XLI | $165.98 | One third from $162.47 | Two closes over **$166.44** → second third; $171.89 the last | **$155.81**; a close under $162 on volume |
| XLB | $48.96 | Flat | Close over **$50.79** (restriction on new commodity longs stays) | March close $46.38 |
| XLE | $60.05 | Half from $60.05 | Close over **$60.89** → second half | Close under **$58.75** |
| XLV | $178.04 | Flat | Two closes over **$181.40** → half; $185.36 → the rest | Close under **$173.55**; 200-day $162.50 below |
| XLU | $42.97 | Flat | Close over **$43.04** → starter; $43.72 full | Starter's stop under $41.67; $39.25 below |
| XLP | $89.14 | Flat (half stopped Mon, +$7.35) | Close over **$89.59** | 200-day $84.64 |
| XLRE | $44.30 | Long from $43.46; Ophelia normal size, short leash | — | Close under **$43.19**; half size on a Friday 10Y over 5%; defensive under $42.13 |
| XLY | $117.67 | Long from $117.67 | Close over $118.33 opens $123.75 | Close under **$115.16** |

**Names with dated triggers or lines:**

| Ticker | Close | Event / Line | Read |
|---|---|---|---|
| **KBH** | $39.52 | Tue Dec 22 AMC | -10.0% W/W; whisper below the street; 565 puts to 49 calls at the 40 strike |
| **PAYX** | $109.81 | Tue Dec 22 BMO; whisper $1.30 | Small-business hiring while the NFP flag is carried |
| **NVDA** | $141.22 | 52W closing low **$119.22** (Tue); 200-day $198.41 | +11.8% Thursday; Commerce's 47-entity blacklist came Friday |
| **MU** | $806.37 | Fell 6.2% Friday after Thursday night's print | Over both averages by half a percent; SanDisk -4.4% Friday |
| **ORCL** | $120.46 | — | +24.0%; Cecil does not chase; RPO conversion is the test |
| **GOOGL** | $282.49 | 52W closing low **$262.57** (Tue) | Losing it is XLC's bear case; still under its 50-day ($297.30) |
| **CEG** | $273.67 | 200-day $272.43; hold $258 on a pullback | +21.1% with no contract found |
| **PLD** | $128.86 | 50-day $126.57 | Cecil's add |
| **VZ** | $50.11 | **$50.66** | Cecil trims a third over it |
| **SLB** | $44.82 | **$41.65** | Cecil sells on a close under |
| **XOM** | $154.31 | 200-day **$155.86** | Cecil's first energy buy, not under it |
| **KRE** | $61.19 | 52W intraday low $59.88; 50-day $69.24 | -2.16% in a week XLF rose; RSI 23.8 |
| **HYG** | $76.04 | 52W closing low **$75.95** | Nine cents; did not confirm the rally |
| **LLY** | $1,315.00 | — | Down five straight days; Novo's Glemway approved Thursday |

**The Council book (week of Dec 14, provisional; the tracker scores it Monday).** Booked at Monday's opens: RBLX 20.7% @ $73.525, VICI 19.7% @ $24.13, MSI 16.1% @ $550.52, CSCO 13.3% @ $119.07, HON 12.4% @ $230.87; 17.8% cash. By a fresh Yahoo pull of the five names (not the tracker's numbers): **CSCO +10.0%** ($130.97, a two-year closing high), **MSI +1.4%** ($558.38; $1.34 dividend Tuesday on top), **VICI -2.7%** on price ($23.48; a $0.46 dividend Wednesday takes it to about -0.8%). **Two CORE stops fired Tuesday Dec 15:** **RBLX opened $69.50, under its $69.85 stop**, a gap through the level (low $67.69; Friday $71.85); **HON** traded to $217.27 through **$219.33** (Friday $227.50). Booked at the stop levels the book is about **-0.6%** on price (about -0.7% if RBLX is scored at its $69.50 open; about -0.2% with the two dividends), against **SPY +2.8%** from its $707.55 open (+3.1% with its dividend). Held to Friday without the stops it would have been about **+0.4%**: both stopped names closed the week above their stop. `tracker.py --close` decides the scoring. **One note for the tracker:** Yahoo's Monday bar for HON now shows an open of $228.11 and a high of $230.87; the booked entry equals that high. **The fund lines from the Dec 14 report:** XLK closed **under $153.46** Monday ($153.19) and Tuesday ($152.00), the line under CSCO and MSI, and both then finished up; XLC ($104.85), XLRE ($43.16) and XLI ($155.81) held all week. The book-level line amendment is still open for the owner, so these are recorded, not acted on.

---

## 6. CROSS-SECTOR CONNECTIONS — The Hidden Wires

**Wire 1 — The AI financing chain, run in reverse, and its new loop to the Fed.** Oracle says a $20B raise funds it through FY2030 → **ORCL +24.0%, CRWV +36.2%** (four cents off a 52-week low Monday) → Beijing's account of a Trump–Xi chip offer → **NVDA +10.7%, AMD +22.0%, SMH +10.21%** (semis, tech) → GE Vernova doubles its dividend, Barclays upgrades Caterpillar: **GEV +19.4%, CAT +7.8%, ETN +4.7%, PRIM +13.0%** (industrials) → **CEG +21.1%, VST +11.5%**, back over or near their 200-days (utilities) → **EQIX +7.0%, DLR +7.1%** with no lease announced (real estate) → Alphabet off a 52-week low, **Tesla +12.7%**, Amazon +4.8% (comm services, discretionary). **The same names that fell together on one paused data center rose together on one funding statement.** The loop: Williams names AI spending as a demand shock that lifts prices → January about 85% priced → 10-year 4.979% → the cost of the debt that pays for the build-out. Semis' wild card: "Good news for NVIDIA's order book would be bad news for the cost of the debt that pays for it."

**Wire 2 — The rate chain that broke housing.** Core PPI +0.4% and import prices +0.8% → the 10-year +9.6bp; MBA 30-year 7.32% → **starts and permits 1.191M**, pending sales -18.8% Y/Y (calendar) → **Lennar -15.7%** (alert #280), KBH -10.0%, DHI -9.1%, **ITB -7.92%** in a +3% week (earnings) → **Home Depot -4.0%, Lowe's -4.6%**, second week (discretionary) → **CRH -5.1%, Vulcan -4.1%, PPG -3.8%, Sherwin -3.2%** (materials) → the bond proxies inside funds that rose: SO, DUK, ED, WEC down (utilities); **Realty Income, Simon, Public Storage** down, Safehold at a two-year low (real estate) → **KRE -2.16%**, WaFd at its lowest since April 2025, origination "depressed" (financials). Freddie's rate *fell* to 7.15% and none of it showed.

**Wire 3 — The Hormuz loop.** Reported Iranian attacks on merchant ships (issue #278) → WTI **+5.2% to $81.25**, February Brent about $90 → **XLE +2.09%**, back over its 200-day by 16 cents; refiners and pipelines led (VLO +7.5%, WMB +5.1%) while Exxon, Chevron and Conoco gained 1% → "gasoline relief may be fading" (discretionary); "freight and packaging relief fading," corn, wheat and coffee +3–4% (staples); "a headwind for airlines and transports' fuel bills" (industrials) → headline PPI and retail sales were only soft because gasoline fell, so the next prints lose that help (calendar) → **gold fell 1.7% anyway** and natural gas fell about 10%: the havens did not believe it, and the energy stocks priced a fifth of the barrel's move.

**Wire 4 — The dollar wire.** Musalem and Williams → **DXY 106.62**, a 52-week closing high → import prices rose 0.8% regardless: "the strong dollar isn't disinflating" (calendar) → materials' restriction stays ON in the week **Nucor guided up 16% and Cliffs rose 14.3%**: the one materials group with its own story is the one the rule forbids → copper to a one-year closing low Wednesday; Wells Fargo cuts the copper miners → overseas-sales headwind for PG, KO, PM, MDLZ (staples); healthcare over its 102 translation line → long-term **TIC flows -$13.7B**: foreigners sold while the currency rose → China's work conference offered no stimulus (Bloomberg: "fiscal austerity") → Bitcoin -2.6%.

**Wire 5 — The consumer split.** Retail control +0.7%, claims 181K, UMich 56.4 (calendar) → but the sentiment gain was among stockholders, and non-stockholders' current conditions matched a record low (discretionary) → goods brands broke: **Nike -7.1%** to a 13-year low, Lululemon -5.3% (discretionary); **General Mills** sales miss, **Campbell's -8.9%**, **Hershey -6.1%**, Walmart -1.9% (staples) → services and bargains held: CarMax +81% beat, Carnival and Darden up 6%, TJX +3.6%, Ross +4.7% (earnings, discretionary) → the WFA finds 37% of multinationals plan bigger 2027 media budgets, from 46% (comm services) → yet Meta +3.7% and AppLovin +9.6%. The aggregate says "firm"; the brand-level prints say "choosy."

**Wire 6 — The expiration wire.** A record **$7.6T** of options expired Friday (financials) → volume doubled across the Grid: XLE 50.2M vs 31.8M, Exxon 36.9M vs 15.3M, Verizon 71.9M vs 23.5M, XLRE 11.5M vs 7.8M, XLP 23.6M vs 18.5M, Magnite 23.6M vs 4.0M → four funds closed over a line that day: XLF and XLE over their 200-days, XLY over its 20- and 50-day, XLRE at its best close since Dec 4. **Two desks read the same mechanical volume opposite ways:** financials' Marky "will not read it as demand" and stays flat; energy's Marky takes a half. Monday shows which was right.

---

## 7. SECTOR CONTRADICTIONS — Where the Wikis Disagree

### A. Truth Layer — facts.json against the sector pages

facts.json wins on every row; the sector pages' numbers are recorded here, not restated elsewhere.

| Item | facts.json | Sector-page variant | Why they differ |
|---|---|---|---|
| SPY week | **$727.39**; feed **+3.1%** (price) | +3.47% (Grids B and C, adjusted), "+3.5%" (tech, financials, industrials) | $2.337 dividend ex Dec 18; Canary, semis and the calendar use +3.13% |
| DXY | **106.29** | 106.44 Fri evening (all eleven Grid pages) | Evening read vs close; semis, calendar and Canary carry 106.29 |
| WTI | **$81.25** (CLF27 settle), **+5.2%** | $81.05 (CL=F, tech, financials, industrials, discretionary: the **February** contract after the roll); **$81.60** January Fri evening, "+$4.40, +5.7%" (energy) | Roll and evening reads; the feed's same-contract week is +$4.05. Energy's trigger line (+$5) is unmet on either |
| Brent | — (not in facts.json) | $88.23 (BZ=F, March: tech, materials, staples) vs $90.48 (energy, February, Fri evening) vs **$90.02** (semis, calendar: February, Dec 18 bar) | Contract month and read time |
| Gold | **$3,659.10** (GCZ26), **-1.7%** | $3,675.10 / "about -1.2%" (tech, materials: GC=F); "~$3,678, -1.8%" (semis, calendar) | December gold is in delivery; continuous symbols read a later month |
| Copper | **$5.383** (HG=F), **-0.11%** | $5.47, "about +1.4%" (tech, industrials, materials) | Friday-evening reads; materials flags a volume jump in the continuous symbol |
| 3-month | **4.29%** (^IRX, discount basis) | 4.42% (tech, Treasury par) | ~13bp basis gap |
| 10Y–3M | **+69** | +56 (tech, financials; par) | Same basis gap |
| 2-year, 10Y–2Y | **4.81%** (Thu 12/17), **+17** | 4.81% Fri par, +17 (Grid A, feed) | Agree this week; Canary's same-day Thursday basis is +18 |
| HYG / LQD week | **$76.04 / $103.20** | "HYG +0.4%, LQD -0.1%" (tech, financials, industrials) vs **-0.11% / -0.57%** (Canary, semis, calendar) | Grid A's figures appear to include distributions; price change is negative. The Grid A pages read it as mild confirmation; Canary reads it as none |
| HY OAS | — (not in facts.json) | 376 ⚠️ stale, Thu 12/10 (Canary); "not re-sourced" (Grid A) | FRED refused the series; nobody has a print after Dec 10 |

### B. Same factor, opposite reads

1. **The 10-year up 10bp to 4.98%: ignored, or the whole story?** Tech and semis: "chips rallied against the bond market." Financials: "the shape banks need" (2s10s +17), yet cautious. Real estate: fund +1.68%, normal size, "short leash." Utilities: rose 2.8% while its regulated core fell. Staples, healthcare, materials: "the bond-proxy problem with no safety bid." Calendar: "the likeliest flag to go up." **Nine funds rose with the factor that is the bear case on five pages.**
2. **AI funding: answered or deferred?** Tech: Oracle "answered for itself"; semis: "the funding fear eased." Industrials: the rebound came "with no new answer on who finances the projects." Real estate: "the tape, not a deal." Utilities: no contract found behind CEG's 21%. Financials: Morgan Stanley says the AI bond boom may peak next year. Micron says financing will trim 2027–28 demand. Williams makes the spending itself a rate risk.
3. **The consumer: firm or failing?** Calendar: "The consumer is fine." Discretionary: neutral "because the data improved." Against it: Nike at a 13-year low, the food makers "broke," advertisers less willing, and the sentiment gain confined to stockholders.
4. **Mortgage rates.** Discretionary, materials and real estate cite **Freddie's 7.15%, down from 7.23%** as slight help; financials and the calendar cite **MBA's 7.32%** and "origination stays depressed." The builders fell 6–16% either way. **Real estate's page never mentions starts or permits**, in the week the calendar raised a housing flag.
5. **Cyclicals.** Industrials' Ophelia: machinery to neutral. Calendar's Ophelia: "Cyclicals and manufacturing: stay lean; Empire and Philly disagree and production fell."
6. **Marky against Marky.** Canary's Marky: one of two conditions met, "I want SPY over its 200-day and more than two sectors leading before I call it a turn." The sector Markys opened or re-opened four funds (XLK, SMH, XLE, XLY) by each page's own rule. Both are following written rules; the Grid is longer than its own breadth page says it should be.
7. **Friday's volume** (wire 6): demand on the energy page, mechanics on the financials page.
8. **Credit.** Canary: CCC 27bp tighter, HYG flat, "not confirming, with low confidence." Financials: KRE at a one-year low "tells me funding and credit worries have not gone away." Real estate: small caps "keep the credit stress scenario on the board." Grid A: HYG "+0.4%."

### C. Counts, bases and dates the pages differ on

- **XLE and its 200-day.** Energy: $59.89, price 16 cents **over** (adjusted bars), and Marky bought on it. Canary: $60.30, price 25 cents **under** (unadjusted). Canary says to treat XLE as "on the line, not through it." The README breadth table uses the sector page.
- **SPY 200-day:** $735.89 (Canary, calendar) vs $731.55 (discretionary, adjusted).
- **Thursday's rally:** S&P +3.19%, "semis +8.65%" (utilities, comm services, energy via portfolio-terminal) vs SPY +3.30%, SMH +8.33% (calendar, semis). Index vs ETF.
- **Nike's quarter:** "a miss on both lines," trigger issue #276 (discretionary: $0.37 vs $0.38 Benzinga; revenue ~$11.0B vs ~$11.08B) vs "0.0%, not alert-triggering" (earnings: $0.37 vs $0.37 yfinance; Finviz $0.39; revenue vs $11.11B). Same print, a miss on one page and in line on another; discretionary logs its call as a judgment.
- **Micron's guide:** "short of some estimates" (tech, headlines only) vs "$68.0B, a hair over the $67.64B consensus" (semis) vs "above $67.38B" (earnings, S&P consensus). EPS consensus $38.44 (semis), $38.50 (Finviz), $38.28 (EW). Next report Mar 24 (Yahoo) vs Mar 17 (Finviz).
- **NVIDIA:** 8.5x forward (tech) vs 14.8x trailing (semis); next report Feb 24 (Yahoo) vs Feb 17 (Finviz) vs Feb 16 (EW). **Broadcom:** 12.7x forward vs 41.8x trailing; 6.4% vs 6.2% over its 200-day.
- **Commerce's Friday action:** "added chip and cloud firms to its blacklist" (tech, WSJ headline) vs "47 foreign entities ... over chip-diversion risk" (semis, Axios/CBS). Same event; semis has the detail.
- **Costco, corrected:** the earnings page restates last week's "+14.5% beat" as about 0% after $0.73 of one-time items, closing last week's three-verdict entry.
- **NVIDIA's 10-Q, corrected:** filed Dec 9 per SEC EDGAR; last week's earnings page had called it still open.
- **Staples' 50-day:** $89.09 at Monday's stop and $89.59 at Friday's close on the same page; both are that day's value, and the table uses Friday's.
- **1-year returns:** XLK +21.3% (tech, 252 sessions) vs +16.8% (feed); SMH ~+35.5% vs +32.5%; XLE +40.0% vs +39.1%; XLV +17.7% vs +16.4%; XLI +9.3% vs +7.4%. The README scorecard uses the feed.

---

## 8. MACRO CALENDAR IMPACT — A Holiday Week With One Print That Matters

**What this week's data did to the posture.** It took away the comfortable version of last week's story. A week ago the 10-year had fallen under 5% because growth looked weak, and inflation looked finished. This week the consumer turned out firm (control +0.7%, claims 181K), pipeline inflation turned up (core PPI +0.4%, import prices +0.8%), and two Fed presidents asked for more hikes. So the 10-year is back at **4.979%**, for the opposite reason. Five triggers hit: **core PPI over +0.3%, retail control over +0.5%, starts under 1.20M with pending sales negative, import prices over +0.5%, LEI at -0.5%.** Flags: **three, up from two.** Housing is the live one; VIX > 22 is a technical carry at 17.39 (three of five closes were over); NFP is a month-old print. The calendar's own caveat: the count overstates the danger, and the risk that is not on the list yet is rates.

**Next week's gauntlet** (no CPI, NFP or FOMC; markets close 1:00 PM Thursday and all day Friday):
- **Mon Dec 21:** Chicago Fed index (prior -0.06; under -0.35 = broad activity joins housing). 3M/6M bills (3M over 4.30% = January fully priced). The missing credit prints.
- **Tue Dec 22:** Conference Board confidence (cons 101.6; under 95 = the consumer joins housing; a beat would be the fourth straight and a "consensus stale" flag). Richmond Fed (cons 4). **20-year auction** (prior 5.459%; over 5.50% = the long end leads). PAYX before the open; **KB Home** after the close.
- **Wed Dec 23 (🔴 Critical):** **November PCE** (core cons +0.2%, 3.3% Y/Y; Citi 3.4%), **Q3 GDP third estimate** (cons 4.3%), durable goods, **new home sales** (cons 0.66M; under 0.64M hardens the housing flag; five straight housing misses say consensus may be too optimistic), EIA crude, GDPNow (prior 1.5%; under 1.0% = the growth scare returns). All inside 90 minutes.
- **Thu Dec 24:** Claims (cons 190K; over 215K = layoffs). Freddie Mac's mortgage rate. Early close.
- **Fri Dec 25:** Closed.
- **Beyond:** WTI January expiry about Dec 21; GTE and CRK deal closes by year-end; **Congress ends Jan 3** (the defense bill's chip curbs die without a deal); AZZ, STZ, CALM Jan 6; **US–China truce expires Jan 10**; Virginia rules on NextEra–Dominion by Jan 11; **UNH opens the season Jan 12**, banks Jan 14–15; TSMC Jan 15; Eaton Fire bellwether trial Jan 25; **FOMC Jan 27**.

**How it hits the Council's posture.** One print decides the week, in a thin tape. **Core PCE at +0.3% or 3.4%:** January fully priced, the 10-year over 5.00%, the rates flag back up on the weekly close; that hits the funds Marky just bought with the widest stops (SMH 11.8% away, XLK 12.0%), takes real estate to half size, and ends Ophelia's defense of duration. **Core at +0.2%:** the 10-year may still not clear, starting 2.1bp from the line; the rally's test becomes whether anything besides chips leads. **Core at +0.1% or less:** January odds fall under 70% and the lagging funds are cents from their entry lines. New home sales and KB Home say whether housing is a rate story spreading or a company story contained.

**The posture into Monday.** Bills first at **4.29%**. Cash: hold last week's raise; first slice back on a SPY close over **$735.89** with the 10-year under 5.00%. Duration: hold, don't add. Equities: Marky long XLC and XLY (full), XLRE, a half of XLE and a third each of XLK, SMH and XLI; five funds flat with written re-entry lines; no adds before Wednesday's print (semis). Housing-linked risk reduced. Consumer neutral. Cyclicals lean. Energy neutral, half size at most. AI-capex underweight, "but I'll accept Marky's third." Materials restricted while DXY sits over 101. Zero high yield until the spreads are read. The Council's own book comes in with two of five names stopped on Tuesday and about half in cash: the question for Monday's scan is whether to redeploy three trading days before a holiday, with PCE in the middle.

---

*Last updated by Saturday Research Crew: 2026-12-20 (Synthesis Agent, single-agent sequential run, LATE: scheduled Saturday 2026-12-19 20:26 ET, interrupted before any write, run Sunday ~22:10 ET; STEP 0a input guard passed 5 of 5 at first look, no wait; all market data as of Fri 2026-12-18 closes)*
*Next update: Every Saturday 8:26 PM ET*
*Data sources: macro/facts.json (canonical macro, generated 2026-12-19), data/market_state.json (as_of 2026-12-18), the fifteen wikis in wiki/, a Yahoo pull of the Council book's five names and SPY (Dec 14–18 daily bars) for the provisional mark; Council book entries and stops from portfolio/current.yaml and the 2026-12-14 cron.log booking line*
