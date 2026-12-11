# 182-ticker universe (ported from constants.ts / data/ticker_ledger.ts)

# Taken out of the feed 2026-11-25, both acquired for cash and stock and
# delisted: KVUE by Kimberly-Clark (no bar after 2026-10-30), ROKU by Fox
# (trading halted before the 2026-11-09 open; that day's bar is a print on
# volume 0). Neither is a rename, so neither goes in RENAMED: the acquirer is
# another company, and KMB is in the feed under its own symbol. Every week
# already committed keeps their bars and `missing` entries as written.
#
# Taken out 2026-12-11: AES, taken private by a GIP and EQT consortium at $15
# a share (closing reported for 2026-12-02). Its last traded bar is
# 2026-12-01; the provider then served 2026-12-03 and 2026-12-04 as copies of
# that print (same 74,496,917 volume) and nothing from 2026-12-07. Those two
# rows kept it waited for, so the daily job declined every evening attempt
# before 02:00 ET, and 2026-12-08 was lost when its morning attempt started
# past the next close. Not a rename. Committed files keep it as written.
AVAILABLE_TICKERS = [
    # Tech & Comm Services
    "AAPL", "ACN", "ADBE", "ADSK", "AKAM", "AMAT", "AMD", "ANET", "APH", "AVGO",
    "CDNS", "CRM", "CSCO", "FTNT", "GOOG", "GOOGL", "HPE", "INTC", "INTU",
    "IONQ", "KLAC", "LRCX", "META", "MSFT", "MSI", "MU", "NFLX", "NOW", "NTLA",
    "NVDA", "NXPI", "ORCL", "PANW", "QBTS", "QCOM", "QUBT", "RBLX", "RGTI",
    "SIDU", "SMCI", "SNPS", "SYM", "TEL", "TER", "VSAT", "ZS",
    # Consumer & Retail
    "ABNB", "AMZN", "AZO", "CMG", "COST", "DPZ", "HD", "HLT", "KDP", "KMB", "KO",
    "LOW", "MAR", "MCD", "MDLZ", "MNST", "MO", "NKE", "ORLY", "PEP", "PG", "ROST",
    "SBUX", "SJM", "TGT", "TPR", "TSLA", "WMT", "YUM",
    # Financials
    "AFL", "AIG", "AJG", "ALL", "AMP", "AON", "APO", "AXP", "BAC", "BNY", "BLK",
    "BX", "C", "CB", "CME", "COIN", "CPAY", "GS", "HIG", "JKHY", "JPM", "KEY",
    "KKR", "MA", "MCO", "MRSH", "MS", "PAYX", "PGR", "PRU", "PYPL", "SPGI", "TROW",
    "TRV", "UPST", "V", "WFC", "WRB",
    # Healthcare
    "ABBV", "AMGN", "BAX", "BDX", "BFLY", "BIIB", "BMY", "BSX", "CI", "CVS",
    "DHR", "DXCM", "ELV", "EW", "GEHC", "GILD", "HCA", "HUM", "IDXX", "ILMN",
    "IQV", "ISRG", "JNJ", "LLY", "MCK", "MDT", "MRK", "MRNA", "PFE",
    "REGN", "SOLV", "SYK", "TMO", "UNH", "VEEV", "VRTX", "ZTS",
    # Industrials & Aerospace
    "AXON", "BA", "CARR", "CAT", "CPRT", "CSX", "CTAS", "DE", "EMR", "ETN",
    "FAST", "FDX", "GD", "GE", "GEV", "GWW", "HON", "ITW", "JCI", "LMT", "MMM",
    "NDSN", "NOC", "NSC", "ODFL", "OTIS", "PCAR", "PH", "PNR", "PWR", "ROP",
    "RSG", "RTX", "TDG", "TXT", "UNP", "UPS", "URI", "VMI", "WM", "XYL",
    # Energy & Materials
    "APD", "BKR", "CVX", "DD", "DOW", "ECL", "EOG", "FCX", "HAL", "KMI",
    "LIN", "LYB", "MPC", "NEM", "NUE", "OKE", "OXY", "PPG", "PSX", "SHW", "SLB",
    "VLO", "WMB", "XOM",
    # Real Estate
    "AMT", "ARE", "VMRK", "BXP", "CBRE", "CCI", "COLD", "COR", "CPT", "DLR",
    "EQIX", "ESS", "EXR", "FRT", "GLPI", "HST", "INVH", "IRM", "KIM",
    "MAA", "O", "DOC", "PLD", "PSA", "REG", "SBAC", "SPG", "UDR", "VICI",
    "VTR", "WELL", "WY",
    # Utilities
    "AEP", "ATO", "AWK", "CMS", "CNP", "D", "DUK", "ED", "EIX", "ES",
    "ETR", "EVRG", "EXC", "FE", "LNT", "NEE", "NI", "NRG", "PEG", "PPL", "SO",
    "SRE", "WEC", "XEL",
]

# Out-of-cycle universe review, 2026-09-21 (owner-approved; wiki/universe.md).
# Seven tickers had stopped printing. Renamed in place: BK -> BNY (2026-05-21),
# MMC -> MRSH (2026-01-14), PEAK -> DOC (2024-03-04). AVB and EQR merged into
# Vivmark Residential, VMRK, trading from 2026-08-18. Removed: HES (acquired by
# CVX, 2025-07-18) and EA (taken private, delisted 2026-08-04). 277 -> 274.
# data_utils.SECTOR_MAP keeps the old tickers so replays of old weeks still
# resolve their sectors.
STOCK_UNIVERSE = sorted(AVAILABLE_TICKERS)

# The same renames, for the tools: old symbol -> the symbol the company trades
# under now. The provider serves a renamed company's whole history under the
# new symbol, so the panel keeps one symbol a week per company.
# scripts/backfill_weekly.py --merge never adds the old symbol, and adds the
# new one only after the old one's last bar; truth_check --feed fails a week
# that holds both (DATA_FEED.md sec.1, "One company, one symbol a week").
# Record the next rename here when it is recorded above. truth_check.py
# repeats the map, and a test holds the two equal.
#
# One old symbol to one new one. A merger of two listed companies is not a
# rename: AVB was absorbed, no symbol serves its history, and with AVB -> VMRK
# here every week that holds AVB and EQR would read as one company twice. A
# symbol that comes back as another company's leaves the map.
RENAMED = {"BK": "BNY", "MMC": "MRSH", "PEAK": "DOC", "EQR": "VMRK"}
assert len(set(RENAMED.values())) == len(RENAMED), (
    "RENAMED maps two old symbols to one new one: that is a merger, and the "
    "tools would take the two companies for one")
assert not any(old == new for old, new in RENAMED.items()), (
    "RENAMED maps a symbol to itself")


def earlier_symbols(ticker):
    """The symbols a company traded under before `ticker`, nearest first."""
    out, seen, frontier = [], {ticker}, [ticker]
    while frontier:
        now = frontier.pop(0)
        for old, new in RENAMED.items():
            if new == now and old not in seen:
                seen.add(old)
                out.append(old)
                frontier.append(old)
    return out


def later_symbols(ticker):
    """The symbols a company has traded under since `ticker`, nearest first."""
    out, seen = [], {ticker}
    while True:
        new = RENAMED.get(ticker)
        if new is None or new in seen:
            return out
        seen.add(new)
        out.append(new)
        ticker = new

# 44 tickers added to the committed weekly panel on 2026-08-26 (BACKFILL_44,
# repo-side merge with per-series provenance). The DATA FEED must keep them:
# equity_universe() includes this set so the Saturday builder's full-file
# rewrite never silently drops them (the exact failure mode of the 8/26
# incident, this time through the "normal" path). The ENGINES do not scan
# these -- they stay on STOCK_UNIVERSE so Monday fetch time is unchanged.
BACKFILL_44_TICKERS = [
    "ALB", "BKNG", "BLFS", "CALM", "CCJ", "CEG", "COP", "CRSP", "CRWD", "CVNA",
    "DDOG", "DIS", "FIVE", "FIZZ", "FSLR", "HIMS", "IMAX", "INOD", "LNG", "LYV",
    "MLM", "MOD", "MP", "MTCH", "OKLO", "ORA", "PLTR", "PM", "RDDT", "RKLB",
    "SCHW", "SM", "SOFI", "SOUN", "SPCX", "SPOT", "SSD", "STZ", "TMUS", "TSM",
    "TTWO", "ULTA", "UMH", "VST",
]

# ---------------------------------------------------------------------------
# The price feed, and the analysis universe inside it
# ---------------------------------------------------------------------------
# PRICE_FEED_UNIVERSE is what data/weekly and data/daily commit, beside the
# sixteen index and sector ETFs snapshot.equity_universe() adds to it: every
# name the feed fetches. STOCK_UNIVERSE is what the ENGINES scan and is
# deliberately narrower, so Monday fetch time is unchanged; the 44 backfilled
# names are fed and stored but not scanned.
#
# This constant exists because its absence was a live defect. Commit 009f7f6
# added SECTOR_FOCUS_110, FOCUS_TICKERS and two asserts; 7cf7025 deleted all
# four and left AVAILABLE_TICKERS at 277. The assert that broke was
# `FOCUS_TICKERS <= STOCK_UNIVERSE`, which cannot hold at 277 -- only 66 of the
# 110 are in it -- so the block was removed rather than the bound corrected.
# CLAUDE.md went on documenting all of it for two weeks and nothing failed,
# because this repo has no config-drift gate.
#
# The correct bound is the FEED, not the engine set. 277 | 44 = 321, which is
# the number the docs claimed all along.

# ---------------------------------------------------------------------------
# The Council's universe (Council v2, decided with the owner 2026-09-21)
# ---------------------------------------------------------------------------
# The owner's own watchlist, 111 names (Finviz export 2026-09-21): the 109
# stocks of the sector-focus set below plus two macro ETFs, BTC (Grayscale
# Bitcoin Mini Trust) and GLD. The CSV carries
# each name's sector: the heatmap/wiki sector for stocks, "Macro Assets" for
# the ETFs. It is NOT yet what the engines scan: Council v2 moves all three
# members onto it once the Testing Room has checked each new job
# (lab/council_v2.md). Refresh it from a new export when the owner edits the list.
def _load_council_watchlist():
    import csv
    import os
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "council_watchlist.csv")
    with open(path, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


COUNCIL_WATCHLIST_ROWS = _load_council_watchlist()
COUNCIL_WATCHLIST = sorted(r["Ticker"] for r in COUNCIL_WATCHLIST_ROWS)
COUNCIL_SECTORS = {r["Ticker"]: r["Sector"] for r in COUNCIL_WATCHLIST_ROWS}
assert len(COUNCIL_WATCHLIST) == len(set(COUNCIL_WATCHLIST)), "council watchlist repeats a name"

# 2026-09-21: 274 | 44 = 318 after the out-of-cycle review; the Council
# watchlist adds BTC and GLD, so the feed carries v2 = 320. (AVB was fed
# without being scanned until the heatmap's watchlist dropped it, the same day.)
PRICE_FEED_UNIVERSE = sorted(set(STOCK_UNIVERSE) | set(BACKFILL_44_TICKERS)
                             | set(COUNCIL_WATCHLIST))
# Both writers fetch this through snapshot.equity_universe(), which reads this
# constant. Until 2026-10-06 that function spelled the union out again, without
# the watchlist, so the 320 above was true of the daily files only: BTC and GLD
# were in no weekly file, in `series` or in `missing`. Both were merged into
# all 113 weeks that day (provenance.series), and truth_check --config holds
# the writer and the newest weekly file to every name here.


# ---------------------------------------------------------------------------
# Sector-focus set
# ---------------------------------------------------------------------------
# The Seven Orbs watchlist: 11 GICS sectors of ten names, equal-weighted into
# sector baskets for breadth, relative momentum and volume confirmation. Real
# Estate has held nine since 2026-09-21: AVB, never on the owner's list and
# merged into VMRK, left when the heatmap adopted that list. The name keeps
# its 110, like the heatmap's watchlist_110.csv; FOCUS_SIZE is the count.
# This is the ANALYSIS universe. The price feed above is deliberately wider --
# dropping to 110 would strip coverage from 22 names Arena and the portfolio
# actively hold (C, MRK and SIDU among them).
#
# Authoritative copy lives in the sector-regime-heatmap repo at
# config/watchlist_110.csv, cap-descending. Keep them in sync: this copy is a
# transcription and the CSV wins any disagreement.
SECTOR_FOCUS_110 = {
    "Communication Services": ["META", "NFLX", "TMUS", "DIS", "SPOT", "TTWO", "LYV", "RDDT", "MTCH", "IMAX"],
    "Consumer Discretionary": ["AMZN", "TSLA", "HD", "MCD", "BKNG", "ABNB", "CVNA", "NKE", "ULTA", "FIVE"],
    "Consumer Staples": ["WMT", "COST", "KO", "PG", "PM", "PEP", "MDLZ", "STZ", "CALM", "FIZZ"],
    "Energy": ["XOM", "CVX", "COP", "VLO", "WMB", "SLB", "LNG", "CCJ", "FSLR", "SM"],
    "Financials": ["JPM", "V", "MA", "GS", "SCHW", "BLK", "PGR", "COIN", "SOFI", "UPST"],
    "Healthcare": ["LLY", "JNJ", "UNH", "TMO", "VRTX", "ISRG", "REGN", "HIMS", "CRSP", "BLFS"],
    "Industrials": ["SPCX", "CAT", "GE", "DE", "ETN", "LMT", "CSX", "HON", "RKLB", "MOD"],
    "Materials": ["LIN", "NEM", "FCX", "SHW", "ECL", "NUE", "MLM", "ALB", "MP", "SSD"],
    "Real Estate": ["WELL", "PLD", "EQIX", "AMT", "SPG", "PSA", "O", "VICI", "UMH"],
    "Technology": ["NVDA", "GOOGL", "TSM", "AMD", "PLTR", "CRWD", "DDOG", "RGTI", "SOUN", "INOD"],
    "Utilities": ["NEE", "CEG", "D", "SRE", "XEL", "VST", "ATO", "AWK", "OKLO", "ORA"],
}

FOCUS_TICKERS = sorted(t for ts in SECTOR_FOCUS_110.values() for t in ts)
# Declared, not derived, so a dropped row still fails; the heatmap's
# config/watchlist.yaml declares the same number (universe_size).
FOCUS_SIZE = 109

assert len(SECTOR_FOCUS_110) == 11, "sector focus set must hold all 11 GICS sectors"
assert len(FOCUS_TICKERS) == FOCUS_SIZE, f"sector focus set must hold exactly {FOCUS_SIZE} names"
assert len(set(FOCUS_TICKERS)) == FOCUS_SIZE, "sector focus set must not repeat a name"
# Bound against the FEED, not the engine set. This is the assert that was
# wrong before and took the whole block down with it.
assert set(FOCUS_TICKERS) <= set(PRICE_FEED_UNIVERSE), (
    "focus set must be a subset of the price feed; missing: "
    + ", ".join(sorted(set(FOCUS_TICKERS) - set(PRICE_FEED_UNIVERSE))))


# Engine configuration constants (ported from constants.ts ENGINE_CONFIG)
ENGINE_CONFIG = {
    "max_position_size": 0.30,
    "min_position_size": 0.05,   # was 0.10 (2026-09-13): the floor DELETES
    # rather than floors, so a 9% conviction became 0%. Combined with the
    # vote-weight skew that is how broadly-supported names were lost.
    "consensus_alpha": 0.3,
    "big_win_threshold": 0.03,
    "big_loss_threshold": -0.03,
}


# ---------------------------------------------------------------------------
# Scan universe resolution (2026-09-13)
# ---------------------------------------------------------------------------
def scan_universe(as_of=None):
    """The tickers the engines actually score.

    Defaults to STOCK_UNIVERSE. With COUNCIL_SCAN_SOURCE=panel it resolves to
    whatever the committed weekly panel can support, which is wider and far
    less large-cap-skewed: measured against the 110-name curated watchlist,
    STOCK_UNIVERSE reaches 89/74/59/10 percent of Mega/Large/Mid/Micro names,
    and the panel reaches 100 percent of every tier. Delisted names drop out on
    their own because the feed records them in missing[] and never writes a bar.

    Imported lazily: panel_source imports data_utils, which imports this
    module, so a top-level import would be circular.
    """
    try:
        from scan_pipeline import panel_source
    except Exception:
        return STOCK_UNIVERSE
    base = STOCK_UNIVERSE
    if panel_source.enabled():
        names = panel_source.universe(as_of=as_of)
        base = names or STOCK_UNIVERSE

    # Wiki wildcard lane (2026-09-13, opt-in via COUNCIL_WIKI_WILDCARDS=1).
    # The sector wikis publish a SMALL/MID-CAP WATCH table every Saturday with
    # live-verified sub-$5B names, and none of them could ever be picked: the
    # engines iterate a fixed universe and wiki_signals only nudges names
    # already in it. Measured 2026-09-13, 0 of 21 such names were reachable.
    # Admitting them here is the only path by which that section affects a
    # book. Graduated names drop out on their own via the cap re-check.
    try:
        from scan_pipeline import wiki_wildcards
        if wiki_wildcards.enabled():
            extra = wiki_wildcards.tickers(base_universe=base)
            if extra:
                return sorted(set(base) | set(extra))
    except Exception as exc:
        print("[wildcards] lane unavailable (non-fatal): %s" % exc)
    return base
