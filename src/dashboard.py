"""
dashboard.py — Streamlit live dashboard for the XST vs XQQ monitor.
Reads live data from GitHub and auto-refreshes every 30 minutes.
Hosted on Streamlit Community Cloud.
"""

from io import StringIO
from pathlib import Path

import math
import sys
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

if __name__ == "__main__" and not __package__:
    root = str(Path(__file__).resolve().parent.parent)
    if root not in sys.path:
        sys.path.insert(0, root)
    from src.entry import run

    run()
    st.stop()

if __package__:
    from . import github_data
    from .research_dashboard import render_research_tab
    from .switch_comparison import compare_since_first_switch
    from .spread import (
        SWITCH_UP_THRESHOLD_PCT as SWITCH_UP_THRESHOLD,
        SWITCH_DOWN_THRESHOLD_PCT as SWITCH_DOWN_THRESHOLD,
        holding_delta, switch_signal, switch_threshold,
    )
else:
    import github_data
    from research_dashboard import render_research_tab
    from switch_comparison import compare_since_first_switch
    from spread import (
        SWITCH_UP_THRESHOLD_PCT as SWITCH_UP_THRESHOLD,
        SWITCH_DOWN_THRESHOLD_PCT as SWITCH_DOWN_THRESHOLD,
        holding_delta, switch_signal, switch_threshold,
    )
try:
    from streamlit_autorefresh import st_autorefresh
except ImportError:
    st_autorefresh = None

REFRESH_SECONDS = 30 * 60
MARKET_TIMEZONE = "America/Toronto"
DEFAULT_SWITCH_INPUTS = {
    "holding": "XST",
    "last_switch_date": "2026-04-24",
    "cost_basis": {
        "XST": 62.86,
        "XQQ": 66.14,
    },
    "approx_amount_cad": 440000.0,
}

try:
    st.set_page_config(page_title="XST vs XQQ Monitor", layout="wide")
except st.errors.StreamlitAPIException:
    pass  # already configured by the multipage entrypoint
st.title("XST vs XQQ Live Monitor")


def get_query_param(key: str, default: str) -> str:
    if hasattr(st, "query_params"):
        value = st.query_params.get(key, default)
        if isinstance(value, list):
            return value[0] if value else default
        return value

    # Backward-compatible fallback for older Streamlit versions.
    values = st.experimental_get_query_params().get(key, [default])
    return values[0] if values else default


def set_query_param(key: str, value: str) -> None:
    if hasattr(st, "query_params"):
        st.query_params[key] = value
        return

    params = st.experimental_get_query_params()
    params[key] = [value]
    st.experimental_set_query_params(**params)


@st.cache_data(ttl=REFRESH_SECONDS)
def load_log() -> pd.DataFrame:
    expected_columns = ["Timestamp", "Price_XST", "Price_XQQ", "Delta_$", "Delta_%", "Signal"]

    try:
        df = pd.read_csv(StringIO(github_data.read_text(github_data.LOG_PATH)))
    except (pd.errors.ParserError, pd.errors.EmptyDataError) as error:
        raise github_data.RemoteDataError("The GitHub price log is not valid CSV.") from error

    missing_columns = [column for column in expected_columns if column not in df.columns]
    if missing_columns:
        raise github_data.RemoteDataError(
            f"The GitHub price log is missing columns: {', '.join(missing_columns)}."
        )
    if "Observation" not in df.columns:
        df["Observation"] = "LIVE"
    df["Observation"] = df["Observation"].fillna("LIVE")

    df["Price_XST"] = pd.to_numeric(df["Price_XST"], errors="coerce")
    df["Price_XQQ"] = pd.to_numeric(df["Price_XQQ"], errors="coerce")
    df["Delta_$"] = pd.to_numeric(df["Delta_$"], errors="coerce")
    df["Delta_%"] = pd.to_numeric(df["Delta_%"], errors="coerce")
    # Normalize mixed formats like "YYYY-mm-dd HH:MM:SS" and "... EDT".
    ts_text = df["Timestamp"].astype(str).str.replace(r"\s+[A-Z]{3}$", "", regex=True)
    df["Timestamp"] = pd.to_datetime(ts_text, utc=False, errors="coerce")
    df = df.dropna(subset=["Timestamp"])
    # Never present a future-dated observation as the current market value.
    now_market = pd.Timestamp.now(tz=MARKET_TIMEZONE).tz_localize(None)
    df = df[df["Timestamp"] <= now_market]
    df = df.sort_values("Timestamp", kind="stable").drop_duplicates(
        subset=["Timestamp", "Observation"], keep="last"
    )
    return df


@st.cache_data(ttl=REFRESH_SECONDS)
def load_position_state() -> dict:
    return github_data.read_position_state()


def parse_price_text(value: str) -> float | None:
    text = str(value or "").strip()
    if not text:
        return None
    try:
        return round(float(text), 4)
    except ValueError:
        return None


def parse_amount_text(value: str) -> float | None:
    parsed = parse_price_text(value)
    if parsed is None or parsed <= 0:
        return None
    return parsed


def get_latest_price_snapshot(price_col: str) -> tuple[float | None, pd.Timestamp | None]:
    if df.empty or price_col not in df.columns:
        return None, None

    snap = df.dropna(subset=[price_col]).sort_values("Timestamp")
    if snap.empty:
        return None, None

    row = snap.iloc[-1]
    return float(row[price_col]), pd.to_datetime(row["Timestamp"], errors="coerce")


if st.button("Refresh from GitHub"):
    load_log.clear()
    load_position_state.clear()

try:
    df = load_log()
except github_data.RemoteDataError as error:
    st.error(str(error))
    st.stop()
latest_raw = df.iloc[-1] if not df.empty else None
valid_df = df[df["Signal"] != "DATA ERROR"].dropna(
    subset=["Price_XST", "Price_XQQ", "Delta_$", "Delta_%"]
)
latest = valid_df.iloc[-1] if not valid_df.empty else None
data_status = (
    f"Latest GitHub observation: {latest_raw['Timestamp']} ET"
    if latest_raw is not None
    else "GitHub price log: waiting for first data update"
)


def render_tendency(
    label: str, change: float, unit_suffix: str, threshold: float,
    percentage_change: float | None = None,
) -> None:
    if change > threshold:
        trend_icon, trend_text, trend_color = "▲", "Up", "#138A36"
    elif change < -threshold:
        trend_icon, trend_text, trend_color = "▼", "Down", "#B22222"
    else:
        trend_icon, trend_text, trend_color = "▶", "Flat", "#666666"

    percentage_text = f" ({percentage_change:+.2f}%)" if percentage_change is not None else ""
    st.markdown(
        f"<div style='font-size:1.02rem; font-weight:600; color:{trend_color};'>"
        f"{label}: {trend_icon} {trend_text} ({change:+.2f}{unit_suffix}{percentage_text} vs previous close)</div>",
        unsafe_allow_html=True,
    )


def render_live_monitor_tab() -> None:
    st.caption(data_status)
    try:
        holding = load_position_state()["holding"]
    except github_data.RemoteDataError as error:
        st.error(str(error))
        return
    other = "XQQ" if holding == "XST" else "XST"
    direction = holding_delta(1.0, holding)
    threshold = switch_threshold(holding)
    st.caption(
        f"Current holding: {holding}. Delta = {holding} - {other}, divided by the average price. "
        f"Switch to {other} when holding-relative delta reaches +{threshold:.1f}%. "
        "All live-chart and table deltas use this current orientation, including older rows. "
        "Stored logs and historical theory keep the fixed XST - XQQ convention."
    )

    if not valid_df.empty:
        today_start = valid_df["Timestamp"].max().floor('D')
        today_df = valid_df[valid_df["Timestamp"] >= today_start]
        prev_day_df = valid_df[valid_df["Timestamp"] < today_start]
        if not today_df.empty and not prev_day_df.empty:
            prev_close_row = prev_day_df.iloc[-1]
            last_row = today_df.iloc[-1]

            render_tendency(
                "Day delta tendency",
                direction * (float(last_row["Delta_%"]) - float(prev_close_row["Delta_%"])),
                " pts",
                0.05,
            )
            for ticker in ("XST", "XQQ"):
                previous_price = float(prev_close_row[f"Price_{ticker}"])
                current_price = float(last_row[f"Price_{ticker}"])
                if not all(math.isfinite(price) and price > 0 for price in (previous_price, current_price)):
                    st.warning(f"Day {ticker} tendency: cannot calculate with invalid current or previous close prices.")
                    continue
                change = current_price - previous_price
                render_tendency(
                    f"Day {ticker} tendency", change, " CAD", 0.01,
                    change / previous_price * 100,
                )
        else:
            st.info("Day tendencies: waiting for both today's data and previous close data.")
    else:
        st.info("Day tendencies: no valid data yet.")

    col1, col2, col3, col4 = st.columns(4)
    if latest is not None:
        col1.metric("XST.TO", f"${float(latest['Price_XST']):.2f}")
        col2.metric("XQQ.TO", f"${float(latest['Price_XQQ']):.2f}")
        delta_val = holding_delta(float(latest["Delta_%"]), holding)
        col3.metric("Delta %", f"{delta_val:+.2f}%")
        col4.metric("Last updated", str(latest["Timestamp"]).split(".")[0])

        signal = switch_signal(delta_val, holding)
        if signal and signal not in ("", "nan"):
            st.error(f"SWITCH SIGNAL: {signal}", icon="🚨")
        else:
            st.success("No active signal — within normal range.")
    else:
        st.warning("No valid price rows yet. Waiting for next successful fetch.")

    if latest_raw is not None and str(latest_raw.get("Signal", "")).strip() == "DATA ERROR":
        ts_txt = str(latest_raw["Timestamp"]).split(".")[0]
        st.warning(f"Latest check at {ts_txt} returned DATA ERROR. Dashboard metrics show the most recent valid row.")

    filter_options = ["Today", "Last week", "Last month", "All time"]

    query_filter = get_query_param("filter", "Last week")
    if query_filter not in filter_options:
        query_filter = "Last week"

    if "date_filter" not in st.session_state or st.session_state["date_filter"] not in filter_options:
        st.session_state["date_filter"] = query_filter

    def sync_filter_query_params() -> None:
        set_query_param("filter", st.session_state["date_filter"])

    def set_date_filter(value: str) -> None:
        st.session_state["date_filter"] = value
        set_query_param("filter", value)

    quick_filter_cols = st.columns(4)
    quick_filter_labels = ["Today", "Last week", "Last month", "All time"]
    for col, label in zip(quick_filter_cols, quick_filter_labels):
        col.button(
            label,
            key=f"quick_filter_{label.replace(' ', '_').lower()}",
            use_container_width=True,
            on_click=set_date_filter,
            args=(label,),
        )

    date_filter = st.selectbox(
        "Date filter",
        options=filter_options,
        key="date_filter",
        on_change=sync_filter_query_params,
    )

    if get_query_param("filter", "") != date_filter:
        set_query_param("filter", date_filter)

    if not df.empty:
        end_ts = df["Timestamp"].max()
        start_ts = None
        if date_filter == "Today":
            start_ts = end_ts.normalize()
        elif date_filter == "Last week":
            start_ts = end_ts - pd.Timedelta(days=7)
        elif date_filter == "Last month":
            start_ts = end_ts - pd.Timedelta(days=30)

        if start_ts is not None:
            filtered_df = df[df["Timestamp"] >= start_ts]
            filtered_valid_df = valid_df[valid_df["Timestamp"] >= start_ts]
        else:
            filtered_df = df
            filtered_valid_df = valid_df
    else:
        filtered_df = df
        filtered_valid_df = valid_df

    st.divider()
    st.subheader(f"Delta % over time ({holding} - {other})")
    if filtered_valid_df.empty:
        st.info("No valid data available for chart yet.")
    view = filtered_valid_df

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=view["Timestamp"],
        y=view["Delta_%"] * direction,
        mode="lines+markers",
        name="Delta %",
        line=dict(color="#1f77b4", width=1.8),
        marker=dict(size=3),
    ))
    fig.add_hline(y=threshold, line_dash="dash", line_color="red",
                  annotation_text=f"+{threshold}% -> switch to {other}")
    fig.add_hline(y=0, line_color="gray", line_width=0.8)
    fig.update_layout(
        height=420,
        margin=dict(l=0, r=0, t=20, b=0),
        yaxis_title=f"Delta % ({holding} - {other})",
        xaxis_title="Timestamp (ET)",
    )
    st.plotly_chart(fig, use_container_width=True)

    st.divider()
    st.subheader("Ticker prices over time")
    if filtered_valid_df.empty:
        st.info("No valid data available for ticker price chart yet.")
    else:
        price_fig = go.Figure()
        price_fig.add_trace(go.Scatter(
            x=filtered_valid_df["Timestamp"],
            y=filtered_valid_df["Price_XST"],
            mode="lines+markers",
            name="XST.TO",
            line=dict(color="#2E8B57", width=2),
            marker=dict(size=3),
            hovertemplate="%{x}<br>XST.TO: $%{y:.2f}<extra></extra>",
        ))
        price_fig.add_trace(go.Scatter(
            x=filtered_valid_df["Timestamp"],
            y=filtered_valid_df["Price_XQQ"],
            mode="lines+markers",
            name="XQQ.TO",
            line=dict(color="#FF8C00", width=2),
            marker=dict(size=3),
            hovertemplate="%{x}<br>XQQ.TO: $%{y:.2f}<extra></extra>",
        ))
        price_fig.update_layout(
            height=380,
            margin=dict(l=0, r=0, t=20, b=0),
            yaxis_title="Price (CAD)",
            xaxis_title="Timestamp (ET)",
            yaxis=dict(tickprefix="$", tickformat=".2f"),
        )
        st.plotly_chart(price_fig, use_container_width=True)

    st.divider()
    st.subheader("Recent log entries")
    recent = filtered_df.tail(50).sort_values("Timestamp", ascending=False).copy()
    recent["Delta_%"] = recent["Delta_%"] * direction
    recent["Delta_$"] = recent["Delta_$"] * direction
    recent["Price_XST"] = recent["Price_XST"].apply(
        lambda x: "" if pd.isna(x) else f"${x:.2f}"
    )
    recent["Price_XQQ"] = recent["Price_XQQ"].apply(
        lambda x: "" if pd.isna(x) else f"${x:.2f}"
    )
    recent["Delta_%"] = recent["Delta_%"].apply(
        lambda x: "" if pd.isna(x) else f"{x:+.2f}%"
    )
    recent["Delta_$"] = recent["Delta_$"].apply(
        lambda x: "" if pd.isna(x) else f"${x:+.2f}"
    )

    def highlight_signal(row):
        sig = str(row.get("Signal", "")).strip()
        if sig and sig not in ("", "nan"):
            return ["background-color: #ffd6d6"] * len(row)
        return [""] * len(row)

    st.dataframe(
        recent[["Timestamp", "Observation", "Price_XST", "Price_XQQ", "Delta_$", "Delta_%", "Signal"]]
        .style.apply(highlight_signal, axis=1),
        use_container_width=True,
        height=400,
    )


def render_since_switch_tab() -> None:
    st.subheader("Since Last Switch: Switched vs No-Switch")
    st.caption(
        "This view uses the latest available price for each ticker independently, "
        "so calculations still work outside business hours even when timestamps differ."
    )
    st.link_button("Edit switch inputs on GitHub", github_data.STATE_EDIT_URL)
    st.caption(
        "Sign in to GitHub, edit position_state.json, and commit to main. "
        "Then use Refresh from GitHub here. No changes are saved on the dashboard server."
    )
    try:
        state = load_position_state()
    except github_data.RemoteDataError as error:
        st.error(str(error))
        return

    state_holding = str(state.get("holding", DEFAULT_SWITCH_INPUTS["holding"])).strip().upper()
    if state_holding not in ("XST", "XQQ"):
        state_holding = DEFAULT_SWITCH_INPUTS["holding"]
    state_switch_date_text = str(state.get("last_switch_date", DEFAULT_SWITCH_INPUTS["last_switch_date"])).strip()
    state_cost_basis = state.get("cost_basis") or {}
    state_xst_text = (
        f"{float(DEFAULT_SWITCH_INPUTS['cost_basis']['XST']):.4f}"
        if state_cost_basis.get("XST") is None
        else f"{float(state_cost_basis.get('XST')):.4f}"
    )
    state_xqq_text = (
        f"{float(DEFAULT_SWITCH_INPUTS['cost_basis']['XQQ']):.4f}"
        if state_cost_basis.get("XQQ") is None
        else f"{float(state_cost_basis.get('XQQ')):.4f}"
    )
    state_amount = pd.to_numeric(state.get("approx_amount_cad"), errors="coerce")
    state_amount_text = (
        f"{float(DEFAULT_SWITCH_INPUTS['approx_amount_cad']):.2f}"
        if pd.isna(state_amount) or float(state_amount) <= 0
        else f"{float(state_amount):.2f}"
    )

    # Build an effective state so defaults are used immediately when file values are missing.
    effective_state = {
        "holding": state_holding,
        "last_switch_date": state_switch_date_text,
        "cost_basis": {
            "XST": parse_price_text(str((state.get("cost_basis") or {}).get("XST") or state_xst_text)),
            "XQQ": parse_price_text(str((state.get("cost_basis") or {}).get("XQQ") or state_xqq_text)),
        },
        "approx_amount_cad": parse_amount_text(str(state.get("approx_amount_cad") or state_amount_text)),
    }

    holding = str(effective_state.get("holding", "")).strip().upper()
    if holding not in ("XST", "XQQ"):
        st.warning("State holding is missing or invalid. Expected XST or XQQ.")
        return

    cost_basis = effective_state.get("cost_basis") or {}
    current_ticker = holding
    previous_ticker = "XQQ" if current_ticker == "XST" else "XST"
    current_entry = pd.to_numeric(cost_basis.get(current_ticker), errors="coerce")
    previous_entry = pd.to_numeric(cost_basis.get(previous_ticker), errors="coerce")

    if pd.isna(current_entry) or pd.isna(previous_entry):
        st.warning(
            "Missing entry prices in position state. Please set both cost_basis values "
            "(XST and XQQ) to evaluate switched vs no-switch."
        )
        return

    current_now, current_now_ts = get_latest_price_snapshot(f"Price_{current_ticker}")
    previous_now, previous_now_ts = get_latest_price_snapshot(f"Price_{previous_ticker}")

    if current_now is None or previous_now is None:
        st.info("No latest price snapshot yet for one or both tickers.")
        return

    comparison_start = pd.to_datetime(
        state.get("last_switch_at") or state_switch_date_text, errors="coerce"
    )
    if pd.notna(comparison_start) and (
        pd.isna(current_now_ts)
        or pd.isna(previous_now_ts)
        or current_now_ts < comparison_start
        or previous_now_ts < comparison_start
    ):
        st.info("Waiting for price observations at or after the last switch before calculating returns.")
        return

    switched_ret = (current_now / float(current_entry)) - 1.0
    no_switch_ret = (previous_now / float(previous_entry)) - 1.0
    edge = switched_ret - no_switch_ret
    approx_amount = pd.to_numeric(effective_state.get("approx_amount_cad"), errors="coerce")
    if pd.isna(approx_amount) or float(approx_amount) <= 0:
        approx_amount = 10000.0

    switched_value_amt = float(approx_amount) * (1.0 + switched_ret)
    no_switch_value_amt = float(approx_amount) * (1.0 + no_switch_ret)
    edge_cad = switched_value_amt - no_switch_value_amt

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Switched return", f"{switched_ret * 100:+.2f}%")
    c2.metric("No-switch return", f"{no_switch_ret * 100:+.2f}%")
    c3.metric("Switch edge (%)", f"{edge * 100:+.2f}%")
    c4.metric("Switch edge ($)", f"${edge_cad:+,.2f}")

    switched_value = (float(previous_entry) / float(current_entry)) * current_now
    no_switch_value = previous_now
    extra_cad = switched_value - no_switch_value

    st.caption(
        f"For approx ${float(approx_amount):,.2f} invested at switch time: "
        f"switched value ${switched_value_amt:,.2f} vs no-switch ${no_switch_value_amt:,.2f} (edge {edge_cad:+,.2f} CAD). "
    )
    st.caption(
        "This is an equal-capital comparison, not an actual share-count valuation. "
        "Trade cash additions or withdrawals are shown separately in Switch History; fees are excluded."
    )
    st.caption(
        f"Normalized to selling 1 share of {previous_ticker} at ${float(previous_entry):.2f} on switch day: "
        f"switched path is {extra_cad:+.4f} CAD versus no-switch."
    )
    current_ts_text = "N/A" if pd.isna(current_now_ts) else pd.Timestamp(current_now_ts).strftime("%Y-%m-%d %H:%M")
    previous_ts_text = "N/A" if pd.isna(previous_now_ts) else pd.Timestamp(previous_now_ts).strftime("%Y-%m-%d %H:%M")
    st.caption(
        f"Latest prices used: {current_ticker} at {current_ts_text} ET and "
        f"{previous_ticker} at {previous_ts_text} ET (timestamps may differ outside market hours)."
    )

    if edge > 0:
        st.success("Switching was better than not switching so far.")
    elif edge < 0:
        st.warning("Not switching would have been better so far.")
    else:
        st.info("Switched and no-switch paths are currently tied.")

    switch_ts = comparison_start
    if pd.notna(switch_ts):
        since_df = valid_df[valid_df["Timestamp"] >= switch_ts].copy()
        if not since_df.empty:
            switched_index = (since_df[f"Price_{current_ticker}"] / float(current_entry)) * 100
            no_switch_index = (since_df[f"Price_{previous_ticker}"] / float(previous_entry)) * 100

            comp_fig = go.Figure()
            comp_fig.add_trace(go.Scatter(
                x=since_df["Timestamp"],
                y=switched_index,
                mode="lines",
                name=f"Switched ({current_ticker})",
                line=dict(color="#2E8B57", width=2),
            ))
            comp_fig.add_trace(go.Scatter(
                x=since_df["Timestamp"],
                y=no_switch_index,
                mode="lines",
                name=f"No-switch ({previous_ticker})",
                line=dict(color="#FF8C00", width=2),
            ))
            comp_fig.add_hline(y=100, line_dash="dot", line_color="gray")
            comp_fig.update_layout(
                height=360,
                margin=dict(l=0, r=0, t=10, b=0),
                yaxis_title="Indexed value (100 = switch date)",
                xaxis_title="Timestamp (ET)",
            )
            st.plotly_chart(comp_fig, use_container_width=True)
        else:
            st.info("No valid rows available after last_switch_date yet.")


def render_switch_history_tab() -> None:
    st.subheader("Switch History")
    st.caption(
        "Recorded trades, newest first. Times are Toronto local time. "
        "Older entries retain known switch prices; unrecorded quantities and times are not estimated."
    )
    st.link_button("Edit switch history on GitHub", github_data.STATE_EDIT_URL)
    try:
        state = load_position_state()
    except github_data.RemoteDataError as error:
        st.error(str(error))
        return

    history = state.get("switch_history", [])
    if not history:
        st.info("No switch history recorded yet. Add confirmed trades to switch_history in position_state.json.")
        return

    rows = []
    for trade in sorted(history, key=lambda item: pd.Timestamp(item["switched_at"]), reverse=True):
        sold_quantity = trade.get("sold_quantity")
        bought_quantity = trade.get("bought_quantity")
        proceeds = (
            round(sold_quantity * trade["sold_price"], 2)
            if sold_quantity is not None else None
        )
        purchase_cost = (
            round(bought_quantity * trade["bought_price"], 2)
            if bought_quantity is not None else None
        )
        cash_added = (
            round(purchase_cost - proceeds, 2)
            if proceeds is not None and purchase_cost is not None else None
        )
        rows.append({
            "Switch time (Toronto)": trade["switched_at"],
            "Sold": trade["sold_ticker"],
            "Shares sold": sold_quantity,
            "Sale price (CAD)": trade["sold_price"],
            "Sale proceeds (CAD)": proceeds,
            "Bought": trade["bought_ticker"],
            "Shares bought": bought_quantity,
            "Buy price (CAD)": trade["bought_price"],
            "Purchase cost (CAD)": purchase_cost,
            "Cash added (CAD)": cash_added,
        })

    st.dataframe(
        pd.DataFrame(rows),
        hide_index=True,
        use_container_width=True,
        column_config={
            column: st.column_config.NumberColumn(format="%.2f")
            for column in (
                "Sale price (CAD)", "Sale proceeds (CAD)", "Buy price (CAD)",
                "Purchase cost (CAD)", "Cash added (CAD)",
            )
        },
    )
    st.caption(
        "Cash added = purchase cost minus sale proceeds, before fees. "
        "Positive means extra cash required; negative means cash left over. This is not a gain or loss. "
        "Append future confirmed trades without replacing earlier entries; monitor signals do not confirm executions."
    )
    st.subheader("Comparison since first switch")
    ordered = sorted(history, key=lambda trade: pd.Timestamp(trade["switched_at"]))
    last_switch = pd.Timestamp(ordered[-1]["switched_at"])
    prices = {}
    timestamps = {}
    for ticker in ("XST", "XQQ"):
        price, timestamp = get_latest_price_snapshot(f"Price_{ticker}")
        if price is None or pd.isna(timestamp) or timestamp < last_switch:
            st.info("Waiting for both ETF prices at or after the latest recorded switch to compare strategies.")
            return
        prices[ticker] = price
        timestamps[ticker] = pd.Timestamp(timestamp).strftime("%Y-%m-%d %H:%M")
    try:
        comparison = compare_since_first_switch(history, prices)
    except ValueError as error:
        st.warning(str(error))
        return
    st.caption(
        f"Starting {ordered[0]['switched_at']} with a hypothetical 10,000 CAD invested in each strategy. "
        "Your switches compound the recorded sale/buy prices, reinvesting all capital with fractional shares. "
        "Cash additions and withdrawals are excluded, not counted as profit. "
        "The 50/50 portfolio is split once and never rebalanced. "
        "Price returns only; dividends, fees and taxes are excluded."
    )
    display_rows = []
    for row in comparison:
        display_rows.append({
            "Strategy": (
                "Your switches" if row["Strategy"] == "Your switches (equal capital)"
                else row["Strategy"]
            ),
            "Initial XQQ": (
                f"${row['Initial XQQ price (CAD)']:.2f}"
                if row["Initial XQQ price (CAD)"] is not None else "-"
            ),
            "Initial XST": (
                f"${row['Initial XST price (CAD)']:.2f}"
                if row["Initial XST price (CAD)"] is not None else "-"
            ),
            "Value": f"${row['Current value (CAD)']:,.2f}",
            "Gain / loss": f"${row['Gain / loss (CAD)']:+,.2f}",
            "Return": f"{row['Return (%)']:+.2f}%",
            "Switch advantage": (
                f"${row['Switching advantage (CAD)']:+,.2f} "
                f"({row['Switching advantage (%)']:+.2f}%)"
            ),
        })
    comparison_html = pd.DataFrame(display_rows).to_html(
        index=False, border=0, table_id="switch-comparison-table", escape=True,
    )
    st.markdown(
        "<style>"
        "#switch-comparison-table {width:100%; table-layout:fixed; font-size:0.85rem;}"
        "#switch-comparison-table th, #switch-comparison-table td "
        "{white-space:normal; overflow-wrap:anywhere; padding:0.45rem 0.3rem; text-align:right;}"
        "#switch-comparison-table th:first-child, #switch-comparison-table td:first-child "
        "{width:20%; text-align:left;}"
        "</style>" + comparison_html,
        unsafe_allow_html=True,
    )
    st.download_button(
        "Download comparison as CSV",
        pd.DataFrame(comparison).rename(
            columns=lambda column: column.replace(" (CAD)", "")
        ).to_csv(index=False),
        file_name="switch_comparison.csv", mime="text/csv",
    )
    st.caption(
        "All dollar amounts are CAD. Each strategy starts with $10,000. "
        "Switch advantage = switching value minus each alternative; "
        "its percentage is this difference divided by the alternative's current value, "
        "not a percentage-point return difference. Positive favors switching. "
        f"Latest prices: XST {prices['XST']:.2f} CAD at {timestamps['XST']} ET; "
        f"XQQ {prices['XQQ']:.2f} CAD at {timestamps['XQQ']} ET. "
        "These normalized values are not actual account balances."
    )


SRC_PATH = Path(__file__).parent
DOCS_PATH = SRC_PATH.parent / "docs" / "monitor.md"

XST_HIST_PATH          = SRC_PATH / "XST Historical Data (1).csv"
XQQ_HIST_PATH          = SRC_PATH / "XQQ Historical Data (1).csv"
DELTA_GROUPED_5Y_PATH  = SRC_PATH / "delta_grouped_5pct_last5y.csv"
DELTA_GROUPED_2Y_PATH  = SRC_PATH / "delta_grouped_5pct_last2y.csv"
REAL_SW_5Y_PATH        = SRC_PATH / "real_switches_last5y_5pct.csv"
REAL_SW_2Y_PATH        = SRC_PATH / "real_switches_last2y_5pct.csv"
STRATEGY_PATH          = SRC_PATH / "strategy_vs_50_50.csv"
IMG_SW_SIGNALS_5Y      = SRC_PATH / "switch_signals_last5y_3pct_5pct.png"
IMG_SW_SIGNALS_2Y      = SRC_PATH / "switch_signals_last2y_3pct_5pct.png"
IMG_SW_DURATION        = SRC_PATH / "switch_duration_graph.png"
IMG_REAL_SW_5Y         = SRC_PATH / "real_switches_last5y_3pct_5pct.png"
IMG_REAL_SW_2Y         = SRC_PATH / "real_switches_last2y_3pct_5pct.png"
ASYM_REAL_SW_5Y_PATH   = SRC_PATH / "real_switches_asym_last5y.csv"
ASYM_REAL_SW_2Y_PATH   = SRC_PATH / "real_switches_asym_last2y.csv"
ASYM_DOCX_PATH         = SRC_PATH / "historical_asymmetric_theory.docx"
IMG_ASYM_SW_SIGNALS_5Y = SRC_PATH / "switch_signals_asym_last5y.png"
IMG_ASYM_SW_SIGNALS_2Y = SRC_PATH / "switch_signals_asym_last2y.png"
IMG_ASYM_REAL_SW_5Y    = SRC_PATH / "real_switches_asym_last5y.png"
IMG_ASYM_REAL_SW_2Y    = SRC_PATH / "real_switches_asym_last2y.png"
IMG_ASYM_SW_DURATION   = SRC_PATH / "switch_duration_asym_last5y.png"


@st.cache_data(ttl=REFRESH_SECONDS)
def load_historical_delta() -> pd.DataFrame:
    """
    Compute signed symmetric delta from the raw historical price CSVs using the
    same formula as the live monitor:
        Delta % = ((XST - XQQ) / ((XST + XQQ) / 2)) * 100
        Signals are flagged using directional thresholds:
            - XST HIGH vs XQQ when delta >= +11.5%
            - XQQ HIGH vs XST when delta <= -7.0%
    Switch events are identified as the first day a new threshold is crossed after
    having been below it (i.e. actual switch trigger, not every signal day).
    """
    xst = pd.read_csv(XST_HIST_PATH, usecols=["Date", "Price"])
    xqq = pd.read_csv(XQQ_HIST_PATH, usecols=["Date", "Price"])
    xst["Price"] = pd.to_numeric(xst["Price"].astype(str).str.replace(",", ""), errors="coerce")
    xqq["Price"] = pd.to_numeric(xqq["Price"].astype(str).str.replace(",", ""), errors="coerce")
    merged = pd.merge(xst, xqq, on="Date", suffixes=("_XST", "_XQQ"))
    merged["Date"] = pd.to_datetime(merged["Date"], errors="coerce")
    merged = merged.dropna().sort_values("Date").reset_index(drop=True)
    avg = (merged["Price_XST"] + merged["Price_XQQ"]) / 2
    merged["Delta %"] = ((merged["Price_XST"] - merged["Price_XQQ"]) / avg) * 100
    merged["Signal"] = merged["Delta %"].apply(
        lambda x: "XST HIGH vs XQQ" if x >= SWITCH_UP_THRESHOLD else (
            "XQQ HIGH vs XST" if x <= -SWITCH_DOWN_THRESHOLD else None
        )
    )
    # Track holding state: only fire a switch when the held stock needs to change.
    # Starting assumption: holding XST (first historical position).
    holding = "XST"
    switch_dates = []
    switch_to    = []
    for _, row in merged.iterrows():
        sig = row["Signal"]
        if sig == "XST HIGH vs XQQ" and holding == "XST":
            switch_dates.append(row["Date"])
            switch_to.append("XQQ")
            holding = "XQQ"
        elif sig == "XQQ HIGH vs XST" and holding == "XQQ":
            switch_dates.append(row["Date"])
            switch_to.append("XST")
            holding = "XST"
    sw = pd.DataFrame({"Date": switch_dates, "SwitchTo": switch_to})
    merged["SwitchEvent"] = merged["Date"].isin(switch_dates)
    merged["_switch_key"] = merged["Date"]
    merged = merged.merge(sw.rename(columns={"Date": "_switch_key"}), on="_switch_key", how="left").drop(columns="_switch_key")
    return merged


@st.cache_data(ttl=REFRESH_SECONDS)
def load_csv(path: Path) -> pd.DataFrame:
    return pd.read_csv(path)


def render_theory_tab() -> None:
    st.subheader("The Historical Theory")
    st.markdown(
        """
        **Strategy logic:** XST (Staples) and XQQ (NASDAQ 100 Hedged) are both Canadian ETFs that tend to
        mean-revert relative to each other. This monitor uses directional triggers:
        **+11.5%** for switching **XST -> XQQ** and **-7.0%** for switching **XQQ -> XST**
        (measured with a symmetric percentage of their average price).

        The charts below use ~14 years of daily closing prices to validate this thesis.
        """
    )

    st.divider()

    # ── 1. Historical delta over time ─────────────────────────────────────────
    st.markdown("#### Historical Delta % over Time (symmetric formula, +11.5% / -7.0% thresholds)")
    if XST_HIST_PATH.exists() and XQQ_HIST_PATH.exists():
        dsig = load_historical_delta()
        sw_rows = dsig[dsig["SwitchEvent"]].copy()

        fig = go.Figure()

        # Shade holding zones between consecutive switch events
        dates     = dsig["Date"].tolist()
        sw_dates  = sw_rows["Date"].tolist()
        sw_tos    = sw_rows["SwitchTo"].tolist()
        # Build zone list: (zone_start, zone_end, holding_in_this_zone)
        boundaries = [dates[0]] + sw_dates + [dates[-1]]
        # Holding before first switch is opposite of what first switch switches TO
        first_holding = "XST" if (not sw_tos or sw_tos[0] == "XQQ") else "XQQ"
        zone_holding = first_holding
        for i in range(len(boundaries) - 1):
            color = "rgba(46,139,87,0.12)" if zone_holding == "XST" else "rgba(210,40,40,0.12)"
            fig.add_vrect(
                x0=boundaries[i], x1=boundaries[i + 1],
                fillcolor=color, opacity=1, layer="below", line_width=0,
            )
            if i < len(sw_tos):
                zone_holding = sw_tos[i]

        # Delta % line
        fig.add_trace(go.Scatter(
            x=dsig["Date"], y=dsig["Delta %"],
            mode="lines", name="Delta %",
            line=dict(color="#1f77b4", width=1.4),
        ))

        # Directional threshold lines
        fig.add_hline(
            y=SWITCH_UP_THRESHOLD,
            line_dash="dash",
            line_color="red",
            annotation_text=f"+{SWITCH_UP_THRESHOLD}% -> switch to XQQ",
        )
        fig.add_hline(
            y=-SWITCH_DOWN_THRESHOLD,
            line_dash="dash",
            line_color="green",
            annotation_text=f"-{SWITCH_DOWN_THRESHOLD}% -> switch to XST",
        )
        fig.add_hline(y=0,  line_dash="dot",  line_color="gray")

        # Switch trigger markers
        xst_sw = sw_rows[sw_rows["SwitchTo"] == "XQQ"]
        xqq_sw = sw_rows[sw_rows["SwitchTo"] == "XST"]
        if not xst_sw.empty:
            fig.add_trace(go.Scatter(
                x=xst_sw["Date"], y=xst_sw["Delta %"],
                mode="markers+text", name="Switch → buy XQQ",
                text="→XQQ", textposition="top center",
                marker=dict(color="red", size=10, symbol="triangle-down"),
            ))
        if not xqq_sw.empty:
            fig.add_trace(go.Scatter(
                x=xqq_sw["Date"], y=xqq_sw["Delta %"],
                mode="markers+text", name="Switch → buy XST",
                text="→XST", textposition="bottom center",
                marker=dict(color="green", size=10, symbol="triangle-up"),
            ))

        fig.update_layout(
            height=440,
            margin=dict(l=0, r=0, t=10, b=0),
            yaxis_title="Delta % (XST − XQQ) / avg",
            xaxis_title="Date",
            legend=dict(orientation="h", y=1.10),
        )
        st.plotly_chart(fig, use_container_width=True)
        st.caption(
            f"Formula: ((Price_XST − Price_XQQ) / ((Price_XST + Price_XQQ) / 2)) × 100 — "
            f"same as the live monitor.  "
            f"{len(sw_rows)} actual switch triggers across {len(dsig)} trading days.  "
            f"Green shading = holding XST, red shading = holding XQQ."
        )
    else:
        st.warning("Historical price CSVs not found.")

    st.divider()

    # ── 1b. Historical delta — last 5 years ───────────────────────────────────
    st.markdown("#### Historical Delta % — Last 5 Years")
    if XST_HIST_PATH.exists() and XQQ_HIST_PATH.exists():
        dsig_all = load_historical_delta()
        cutoff = dsig_all["Date"].max() - pd.DateOffset(years=5)
        dsig5 = dsig_all[dsig_all["Date"] >= cutoff].copy()
        sw5 = dsig5[dsig5["SwitchEvent"]].copy()

        fig5 = go.Figure()

        dates5    = dsig5["Date"].tolist()
        sw_dates5 = sw5["Date"].tolist()
        sw_tos5   = sw5["SwitchTo"].tolist()
        bounds5 = [dates5[0]] + sw_dates5 + [dates5[-1]]
        # Determine holding state at the start of the 5-year window
        # by replaying the full history up to the cutoff
        holding5 = "XST"
        for _, row in dsig_all[dsig_all["Date"] < cutoff].iterrows():
            if row["SwitchEvent"]:
                holding5 = row["SwitchTo"]
        zone_h5 = holding5
        for i in range(len(bounds5) - 1):
            color5 = "rgba(46,139,87,0.12)" if zone_h5 == "XST" else "rgba(210,40,40,0.12)"
            fig5.add_vrect(
                x0=bounds5[i], x1=bounds5[i + 1],
                fillcolor=color5, opacity=1, layer="below", line_width=0,
            )
            if i < len(sw_tos5):
                zone_h5 = sw_tos5[i]

        fig5.add_trace(go.Scatter(
            x=dsig5["Date"], y=dsig5["Delta %"],
            mode="lines", name="Delta %",
            line=dict(color="#1f77b4", width=1.4),
        ))
        fig5.add_hline(
            y=SWITCH_UP_THRESHOLD,
            line_dash="dash",
            line_color="red",
            annotation_text=f"+{SWITCH_UP_THRESHOLD}% -> switch to XQQ",
        )
        fig5.add_hline(
            y=-SWITCH_DOWN_THRESHOLD,
            line_dash="dash",
            line_color="green",
            annotation_text=f"-{SWITCH_DOWN_THRESHOLD}% -> switch to XST",
        )
        fig5.add_hline(y=0,  line_dash="dot",  line_color="gray")

        xst5 = sw5[sw5["SwitchTo"] == "XQQ"]
        xqq5 = sw5[sw5["SwitchTo"] == "XST"]
        if not xst5.empty:
            fig5.add_trace(go.Scatter(
                x=xst5["Date"], y=xst5["Delta %"],
                mode="markers+text", name="Switch → buy XQQ",
                text="→XQQ", textposition="top center",
                marker=dict(color="red", size=10, symbol="triangle-down"),
            ))
        if not xqq5.empty:
            fig5.add_trace(go.Scatter(
                x=xqq5["Date"], y=xqq5["Delta %"],
                mode="markers+text", name="Switch → buy XST",
                text="→XST", textposition="bottom center",
                marker=dict(color="green", size=10, symbol="triangle-up"),
            ))

        fig5.update_layout(
            height=440,
            margin=dict(l=0, r=0, t=10, b=0),
            yaxis_title="Delta % (XST − XQQ) / avg",
            xaxis_title="Date",
            legend=dict(orientation="h", y=1.10),
        )
        st.plotly_chart(fig5, use_container_width=True)
        st.caption(
            f"{len(sw5)} switch triggers in the last 5 years ({len(dsig5)} trading days).  "
            f"Green shading = holding XST, red shading = holding XQQ."
        )
    else:
        st.warning("Historical price CSVs not found.")

    st.divider()

    # ── 2. Delta distribution ──────────────────────────────────────────────────
    st.markdown("#### Delta Distribution — How Often Does the Gap Exceed 5%?")
    dcol1, dcol2 = st.columns(2)
    for col, path, label in [
        (dcol1, DELTA_GROUPED_5Y_PATH, "Last 5 years"),
        (dcol2, DELTA_GROUPED_2Y_PATH, "Last 2 years"),
    ]:
        if path.exists():
            dg = load_csv(path)
            bar_fig = go.Figure(go.Bar(
                x=dg["Delta Range (%)"], y=dg["Occurrences"],
                marker_color=["#2E8B57" if i == 0 else "#d62728" for i in range(len(dg))],
                text=dg["Occurrences"], textposition="outside",
            ))
            bar_fig.update_layout(
                title=label, height=320,
                margin=dict(l=0, r=0, t=40, b=0),
                yaxis_title="Days",
                xaxis_title="Delta range",
            )
            col.plotly_chart(bar_fig, use_container_width=True)

    st.caption(
        "Green bar = within ±5% (hold); red bars = above threshold where a switch signal fires."
    )

    st.divider()

    # ── 3. Switch signals charts (static images) ──────────────────────────────
    st.markdown("#### Switch Signals on Price History")
    icol1, icol2 = st.columns(2)
    if IMG_SW_SIGNALS_5Y.exists():
        icol1.image(str(IMG_SW_SIGNALS_5Y), caption="Last 5 years — 3% & 5% thresholds", use_container_width=True)
    if IMG_SW_SIGNALS_2Y.exists():
        icol2.image(str(IMG_SW_SIGNALS_2Y), caption="Last 2 years — 3% & 5% thresholds", use_container_width=True)

    st.divider()

    # ── 4. Real switches table ─────────────────────────────────────────────────
    st.markdown("#### Real Switches at 5% Threshold")
    rcol1, rcol2 = st.columns(2)
    for col, path, label in [
        (rcol1, REAL_SW_5Y_PATH, "Last 5 years"),
        (rcol2, REAL_SW_2Y_PATH, "Last 2 years"),
    ]:
        if path.exists():
            rsw = load_csv(path)
            col.markdown(f"**{label}**")
            col.dataframe(rsw, hide_index=True, use_container_width=True)

    imgcol1, imgcol2 = st.columns(2)
    if IMG_REAL_SW_5Y.exists():
        imgcol1.image(str(IMG_REAL_SW_5Y), caption="Real switches — last 5 years", use_container_width=True)
    if IMG_REAL_SW_2Y.exists():
        imgcol2.image(str(IMG_REAL_SW_2Y), caption="Real switches — last 2 years", use_container_width=True)

    st.divider()

    # ── 5. Switch duration ────────────────────────────────────────────────────
    st.markdown("#### Switch Duration Distribution")
    if IMG_SW_DURATION.exists():
        st.image(str(IMG_SW_DURATION), caption="How long each switch cycle lasts", use_container_width=True)

    st.divider()

    # ── 6. Strategy vs 50/50 ─────────────────────────────────────────────────
    st.markdown("#### Strategy Return vs Passive 50/50 Split")
    if STRATEGY_PATH.exists():
        strat = load_csv(STRATEGY_PATH)
        # Highlight rows where strategy beats 50/50
        def _highlight_edge(row):
            return ["background-color: #d4edda" if row["Diff vs 50_50 (pp)"] > 0 else ""] * len(row)

        st.dataframe(
            strat.style.apply(_highlight_edge, axis=1).format({
                "Strategy return %": "{:.2f}%",
                "50_50 return %": "{:.2f}%",
                "Diff vs 50_50 (pp)": "{:+.2f} pp",
            }),
            hide_index=True,
            use_container_width=True,
        )
        st.caption(
            "Green rows = switch strategy outperformed a passive 50/50 XST+XQQ portfolio "
            "over the same window."
        )
    else:
        st.info("strategy_vs_50_50.csv not found.")


def _windowed_by_years(df: pd.DataFrame, years: int) -> pd.DataFrame:
    cutoff = df["Date"].max() - pd.DateOffset(years=years)
    return df[df["Date"] >= cutoff].copy().reset_index(drop=True)


def _asymmetric_strategy_return(df: pd.DataFrame) -> tuple[float, int]:
    start_xst = float(df["Price_XST"].iloc[0])
    end_xst = float(df["Price_XST"].iloc[-1])
    end_xqq = float(df["Price_XQQ"].iloc[-1])

    holding = "XST"
    units = 1.0 / start_xst
    switches = 0

    for _, row in df.iterrows():
        delta = float(row["Delta %"])
        pxst = float(row["Price_XST"])
        pxqq = float(row["Price_XQQ"])

        if delta >= SWITCH_UP_THRESHOLD and holding == "XST":
            units = (units * pxst) / pxqq
            holding = "XQQ"
            switches += 1
        elif delta <= -SWITCH_DOWN_THRESHOLD and holding == "XQQ":
            units = (units * pxqq) / pxst
            holding = "XST"
            switches += 1

    final_value = units * (end_xst if holding == "XST" else end_xqq)
    return (final_value - 1.0) * 100.0, switches


def _always_hold_return(df: pd.DataFrame, price_col: str) -> float:
    start_price = float(df[price_col].iloc[0])
    end_price = float(df[price_col].iloc[-1])
    return (end_price / start_price - 1.0) * 100.0


def _passive_5050_return(df: pd.DataFrame) -> float:
    hold_xst = _always_hold_return(df, "Price_XST")
    hold_xqq = _always_hold_return(df, "Price_XQQ")
    return (0.5 * (1.0 + hold_xst / 100.0) + 0.5 * (1.0 + hold_xqq / 100.0) - 1.0) * 100.0


@st.cache_data(ttl=REFRESH_SECONDS)
def build_asymmetric_comparison_table() -> pd.DataFrame:
    hist = load_historical_delta()
    rows = []

    for label, years in (("Last 2 years", 2), ("Last 5 years", 5)):
        w = _windowed_by_years(hist, years)
        strategy_ret, switches = _asymmetric_strategy_return(w)
        hold_xst = _always_hold_return(w, "Price_XST")
        hold_xqq = _always_hold_return(w, "Price_XQQ")
        hold_5050 = _passive_5050_return(w)
        rows.append(
            {
                "Window": label,
                "Thresholds": "+11.5% / -7.0%",
                "Real switches": switches,
                "Asymmetric strategy %": strategy_ret,
                "Always XST %": hold_xst,
                "Always XQQ %": hold_xqq,
                "50/50 %": hold_5050,
                "Edge vs 50/50 (pp)": strategy_ret - hold_5050,
            }
        )

    return pd.DataFrame(rows)

def render_asymmetric_tab() -> None:
    st.subheader("Historical Asymmetric Theory")
    st.caption(
        "Directional thresholds: switch to XQQ at +11.5% delta, "
        "switch to XST at -7.0% delta."
    )

    st.markdown("#### Performance Comparison")
    comp = build_asymmetric_comparison_table()
    st.dataframe(
        comp.style.format(
            {
                "Asymmetric strategy %": "{:.2f}%",
                "Always XST %": "{:.2f}%",
                "Always XQQ %": "{:.2f}%",
                "50/50 %": "{:.2f}%",
                "Edge vs 50/50 (pp)": "{:+.2f} pp",
            }
        ),
        hide_index=True,
        use_container_width=True,
    )

    a_tbl1, a_tbl2 = st.columns(2)
    for col, path, label in [
        (a_tbl1, ASYM_REAL_SW_5Y_PATH, "Asymmetric real switches - last 5 years"),
        (a_tbl2, ASYM_REAL_SW_2Y_PATH, "Asymmetric real switches - last 2 years"),
    ]:
        if path.exists():
            col.markdown(f"**{label}**")
            col.dataframe(load_csv(path), hide_index=True, use_container_width=True)
        else:
            col.info(f"Missing file: {path.name}")

    st.divider()
    a_img1, a_img2 = st.columns(2)
    if IMG_ASYM_SW_SIGNALS_5Y.exists():
        a_img1.image(
            str(IMG_ASYM_SW_SIGNALS_5Y),
            caption="Asymmetric switch signals - last 5 years",
            use_container_width=True,
        )
    if IMG_ASYM_SW_SIGNALS_2Y.exists():
        a_img2.image(
            str(IMG_ASYM_SW_SIGNALS_2Y),
            caption="Asymmetric switch signals - last 2 years",
            use_container_width=True,
        )

    a_img3, a_img4 = st.columns(2)
    if IMG_ASYM_REAL_SW_5Y.exists():
        a_img3.image(
            str(IMG_ASYM_REAL_SW_5Y),
            caption="Asymmetric real-switch premiums - last 5 years",
            use_container_width=True,
        )
    if IMG_ASYM_REAL_SW_2Y.exists():
        a_img4.image(
            str(IMG_ASYM_REAL_SW_2Y),
            caption="Asymmetric real-switch premiums - last 2 years",
            use_container_width=True,
        )

    if IMG_ASYM_SW_DURATION.exists():
        st.image(
            str(IMG_ASYM_SW_DURATION),
            caption="Asymmetric switch duration - last 5 years",
            use_container_width=True,
        )

    st.divider()
    if ASYM_DOCX_PATH.exists():
        with open(ASYM_DOCX_PATH, "rb") as f:
            st.download_button(
                label="Download Historical Asymmetric Theory (DOCX)",
                data=f,
                file_name=ASYM_DOCX_PATH.name,
                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            )
    else:
        st.info("Asymmetric theory DOCX not found.")


def render_docs_tab() -> None:
    if not DOCS_PATH.exists():
        st.warning(f"Documentation file not found: {DOCS_PATH}")
        return
    content = DOCS_PATH.read_text(encoding="utf-8")
    st.markdown(content)


tab_live, tab_since_switch, tab_history, tab_theory, tab_asym, tab_research, tab_docs = st.tabs(
    [
        "Live Monitor",
        "Since Last Switch",
        "Switch History",
        "The Historical Theory",
        "Historical Asymmetric Theory",
        "ETF Research",
        "Documentation",
    ]
)
with tab_live:
    render_live_monitor_tab()

with tab_since_switch:
    render_since_switch_tab()

with tab_history:
    render_switch_history_tab()

with tab_theory:
    render_theory_tab()

with tab_asym:
    render_asymmetric_tab()

with tab_research:
    render_research_tab()

with tab_docs:
    render_docs_tab()

# ── Auto-refresh ──────────────────────────────────────────────────────────────
st.caption(f"Auto-refreshes every {REFRESH_SECONDS}s")
if st_autorefresh is not None:
    st_autorefresh(interval=REFRESH_SECONDS * 1000, key="dashboard_autorefresh")
else:
    st.warning("Automatic refresh is unavailable. Use Refresh from GitHub to reload data.")
