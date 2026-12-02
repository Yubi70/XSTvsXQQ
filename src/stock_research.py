"""Per-ticker switch research: each ticker against the Nasdaq-100 fund of its market.

Reuses the validated download and backtest code of etf_research. Daily closes are
stored in src/stock_research/ and the scenarios are computed from them on demand.
"""

import argparse
from pathlib import Path

import pandas as pd

if __package__:
    from .etf_research import align_pair, backtest, completed_cutoff, download_history, performance
else:
    from etf_research import align_pair, backtest, completed_cutoff, download_history, performance

DATA_DIR = Path(__file__).parent / "stock_research"
# Add a ticker here to give it its own dashboard page; ".TO" tickers use XQQ.TO (CAD), others QQQ (USD).
TICKERS = (
    "XST.TO", "XUT.TO", "XDV.TO", "XEI.TO", "XIC.TO", "RBNK.TO", "VDY.TO", "CDZ.TO", "FSTA",
)
YEARS = (2, 5)
THRESHOLDS = (3, 5)
STRATEGIES = ("Switching", "Held only", "Nasdaq only", "50/50")
SUMMARY_COLUMNS = [
    "Years", "Threshold", "Start", "End", "Sessions", "Strategy", "Final value", "Return %",
    "CAGR %", "Max drawdown %", "Annual volatility %", "Switches", "Excess vs held only (pp)",
    "Excess vs Nasdaq (pp)", "Excess vs 50/50 (pp)",
]


def counterpart(ticker: str) -> tuple[str, str]:
    return ("XQQ.TO", "CAD") if ticker.endswith(".TO") else ("QQQ", "USD")


def data_path(ticker: str) -> Path:
    return DATA_DIR / f"{ticker.replace('.', '_')}.csv"


def load_closes(ticker: str, data_dir: Path = DATA_DIR) -> pd.DataFrame:
    path = data_dir / data_path(ticker).name
    return pd.read_csv(path, parse_dates=["Date"])


def run_scenarios(frame: pd.DataFrame, ticker: str, nasdaq: str) -> tuple[pd.DataFrame, dict, dict]:
    """Return summary rows plus curves and switches keyed by (years, threshold).

    `frame` holds Date, Close_staples and Close_nasdaq for the aligned sessions.
    """
    end = frame["Date"].max()
    rows, curves, switches = [], {}, {}
    for years in YEARS:
        window = frame[frame["Date"] >= end - pd.DateOffset(years=years)].reset_index(drop=True)
        if len(window) < 30:
            continue
        for threshold in THRESHOLDS:
            curve, switched = backtest(window, ticker, nasdaq, threshold)
            curves[(years, threshold)], switches[(years, threshold)] = curve, switched
            result = {
                strategy: performance(curve[column], curve["Date"])
                for strategy, column in zip(STRATEGIES, ("Switching", "Defensive only", "Nasdaq only", "50/50"))
            }
            for strategy in STRATEGIES:
                rows.append({
                    "Years": years, "Threshold": threshold,
                    "Start": window["Date"].iloc[0].date(), "End": window["Date"].iloc[-1].date(),
                    "Sessions": len(window), "Strategy": strategy, **result[strategy],
                    "Switches": len(switched) if strategy == "Switching" else 0,
                    "Excess vs held only (pp)": result[strategy]["Return %"] - result["Held only"]["Return %"],
                    "Excess vs Nasdaq (pp)": result[strategy]["Return %"] - result["Nasdaq only"]["Return %"],
                    "Excess vs 50/50 (pp)": result[strategy]["Return %"] - result["50/50"]["Return %"],
                })
    return pd.DataFrame(rows, columns=SUMMARY_COLUMNS), curves, switches


def refresh(tickers: tuple[str, ...], data_dir: Path = DATA_DIR) -> None:
    cutoff = completed_cutoff(pd.Timestamp.now(tz="UTC"))
    start = cutoff - pd.DateOffset(years=5)
    data_dir.mkdir(parents=True, exist_ok=True)
    cache: dict[str, pd.DataFrame] = {}
    for ticker in tickers:
        nasdaq, _ = counterpart(ticker)
        try:
            for symbol in (ticker, nasdaq):
                if symbol not in cache:
                    print(f"Downloading {symbol}", flush=True)
                    cache[symbol] = download_history(symbol, start, cutoff)
            aligned = align_pair(cache[ticker], cache[nasdaq])
        except Exception as error:  # one bad ticker must not block the others
            print(f"Skipped {ticker}: {error}", flush=True)
            continue
        aligned.to_csv(data_dir / data_path(ticker).name, index=False, date_format="%Y-%m-%d", lineterminator="\n")
        print(f"Saved {ticker}: {len(aligned)} sessions")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tickers", nargs="+", default=list(TICKERS))
    args = parser.parse_args()
    refresh(tuple(args.tickers))


if __name__ == "__main__":
    main()
