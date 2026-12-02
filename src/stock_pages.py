"""Streamlit pages: one dedicated switch-validation page per ticker plus an overview."""

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

if __package__:
    from .stock_profiles import PROFILES
    from .stock_research import (
        THRESHOLDS, TICKERS, YEARS, counterpart, data_path, load_closes, run_scenarios,
    )
else:
    from stock_profiles import PROFILES
    from stock_research import (
        THRESHOLDS, TICKERS, YEARS, counterpart, data_path, load_closes, run_scenarios,
    )

CAVEATS = (
    "Premium is the raw close-price difference between two ETFs, not a valuation; share "
    "prices and splits drive it. Backtests ignore fees, taxes, slippage and FX (CAD and USD "
    "pairs are separate), execute at the same close as the signal, and exclude dividends. "
    "Past results do not establish a future edge."
)


@st.cache_data(ttl=1800, show_spinner=False)
def scenarios(ticker: str):
    nasdaq, _ = counterpart(ticker)
    return run_scenarios(load_closes(ticker), ticker, nasdaq)


def verdict(summary: pd.DataFrame) -> str:
    switching = summary[summary["Strategy"] == "Switching"]
    helped = switching["Excess vs held only (pp)"] > 0
    beats_all = helped & (switching["Excess vs Nasdaq (pp)"] > 0) & (switching["Excess vs 50/50 (pp)"] > 0)
    return (
        f"Switching beat holding the stock in {int(helped.sum())} of {len(switching)} scenarios "
        f"and beat every passive alternative (held, Nasdaq, 50/50) in {int(beats_all.sum())}. "
        "Scenarios with no switches equal holding the stock."
    )


def render_stock_page(ticker: str) -> None:
    nasdaq, currency = counterpart(ticker)
    st.title(f"{ticker} vs {nasdaq}")
    st.subheader("Fund overview")
    profile = PROFILES.get(ticker)
    if profile is None:
        st.info("Fund description and holdings are not available for this ticker.")
    else:
        st.write(profile.description)
        holdings = " · ".join(f"{name} {weight:.2f}%" for name, weight in profile.holdings)
        st.markdown(f"**Largest holdings:** {holdings}")
        st.caption(
            f"Holdings snapshot as of {profile.as_of}; weights can change and are not live. "
            f"[Source: Stock Analysis / Finnhub]({profile.source})"
        )
    st.caption(f"Start in {ticker}; switch to {nasdaq} when {ticker} trades at least the threshold % "
               f"above it, and back when it is that far below. Currency: {currency}.")
    if not data_path(ticker).exists():
        st.warning(f"No data for {ticker}. Run `python -m src.stock_research`.")
        return
    summary, curves, switches = scenarios(ticker)
    if summary.empty:
        st.warning("Not enough history for any scenario.")
        return
    st.info(verdict(summary))
    switching = summary[summary["Strategy"] == "Switching"]
    st.subheader("Scenario results")
    st.dataframe(
        switching[["Years", "Threshold", "Start", "End", "Return %", "CAGR %", "Max drawdown %",
                   "Switches", "Excess vs held only (pp)", "Excess vs Nasdaq (pp)",
                   "Excess vs 50/50 (pp)"]].round(2),
        hide_index=True, width="stretch",
    )
    available = sorted({years for years, _ in curves})
    left, right = st.columns(2)
    years = left.selectbox("Window (years)", available, index=len(available) - 1, key=f"{ticker}-y")
    threshold = right.selectbox("Threshold (%)", THRESHOLDS, key=f"{ticker}-t")
    curve, trades = curves[(years, threshold)], switches[(years, threshold)]
    figure = go.Figure()
    for column, name in (("Switching", "Switching"), ("Defensive only", f"{ticker} only"),
                         ("Nasdaq only", f"{nasdaq} only"), ("50/50", "50/50")):
        figure.add_scatter(x=curve["Date"], y=curve[column], name=name,
                           line={"width": 3 if column == "Switching" else 1.5})
    figure.update_layout(title=f"Growth of 10,000 {currency}", height=420, hovermode="x unified")
    st.plotly_chart(figure, width="stretch")
    premium = go.Figure(go.Scatter(x=curve["Date"], y=curve["Premium %"], name="Premium %"))
    for level in (threshold, -threshold):
        premium.add_hline(y=level, line_dash="dash", line_color="red")
    premium.update_layout(title=f"{ticker} premium over {nasdaq} (%)", height=320)
    st.plotly_chart(premium, width="stretch")
    st.subheader(f"Switches ({len(trades)})")
    if len(trades):
        st.dataframe(trades.round(2), hide_index=True, width="stretch")
    else:
        st.write("No switches: the premium never reached the threshold.")
    with st.expander("All strategies"):
        st.dataframe(summary.round(2), hide_index=True, width="stretch")
    st.caption(CAVEATS)


def overview_table() -> pd.DataFrame:
    frames = []
    for ticker in TICKERS:
        if data_path(ticker).exists():
            summary = scenarios(ticker)[0]
            switching = summary[summary["Strategy"] == "Switching"].drop(columns=["Strategy"])
            frames.append(switching.assign(Ticker=ticker, Vs=counterpart(ticker)[0]))
    if not frames:
        return pd.DataFrame()
    columns = ["Ticker", "Vs", "Years", "Threshold", "Return %", "Switches",
               "Excess vs held only (pp)", "Excess vs Nasdaq (pp)", "Excess vs 50/50 (pp)"]
    return pd.concat(frames, ignore_index=True)[columns]


def render_overview() -> None:
    st.title("Switch validation: all stocks")
    st.caption("Switching vs holding each stock; positive excess means the switch helped.")
    table = overview_table()
    if table.empty:
        st.warning("No data. Run `python -m src.stock_research`.")
        return
    years = st.radio("Window (years)", YEARS, index=len(YEARS) - 1, horizontal=True)
    threshold = st.radio("Threshold (%)", THRESHOLDS, horizontal=True)
    view = table[(table["Years"] == years) & (table["Threshold"] == threshold)]
    st.dataframe(view.sort_values("Excess vs held only (pp)", ascending=False).round(2),
                 hide_index=True, width="stretch")
    st.caption(CAVEATS)


def stock_pages(dashboard) -> list:
    pages = [st.Page(dashboard, title="Live Monitor", url_path="monitor", default=True),
             st.Page(render_overview, title="All stocks", url_path="stocks")]
    for ticker in TICKERS:
        pages.append(st.Page(lambda ticker=ticker: render_stock_page(ticker), title=ticker,
                             url_path=ticker.lower().replace(".", "_")))
    return pages
