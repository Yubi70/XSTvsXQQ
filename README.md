# XST vs XQQ

Cloud-hosted price monitoring and strategy comparisons for XST.TO and XQQ.TO.

## Project Structure
- `src/` — Source code for analysis and comparison
- `tests/` — Unit tests

## Per-stock switch validation

The dashboard is multipage: **Live Monitor**, **All stocks** (ranking), and one
page per ticker (XST, XUT, XDV, XEI, XIC, RBNK, VDY, CDZ, FSTA). Each page backtests
holding that ticker and switching to XQQ.TO (CAD tickers) or QQQ (US tickers) at a
+/-3% or +/-5% close-price premium over 2 and 5 years, compared with holding,
Nasdaq-only and 50/50. To add a ticker, append it to `TICKERS` in
`src/stock_research.py` and run `python -m src.stock_research` (the historical
data workflow also refreshes `src/stock_research/` daily closes).
Each ticker page includes a dated, manually maintained top-holdings snapshot;
the price-history workflow does not update fund descriptions or holdings.
Update `src/stock_profiles.py` when adding a ticker or refreshing a snapshot,
including its source and as-of date.

## Fully remote operation

Your computer can be turned off:

- [Streamlit dashboard](https://xstvsxqq-lngt5gyi4yz7o7hsmiaufr.streamlit.app/):
  displays the live price log and position state directly from GitHub `main`.
- **Price Monitor** in GitHub Actions: collects prices, sends email alerts,
  and commits the price log and position state. It also records Yahoo's daily
  opening and closing prices at the exchange's session times (normally 09:30
  and 16:00 Toronto time), repairing missing records on later runs.
- **Refresh Historical Price Data** in GitHub Actions: updates historical
  datasets and analysis artifacts on weekdays.
- **Position editing**: use **Edit switch inputs on GitHub** in the dashboard.
  GitHub sign-in and repository permissions control who can commit changes.
  The dashboard never writes to a temporary server file and needs no write token.

Data is cached for 30 minutes. Use **Refresh from GitHub** after committing a
position edit. GitHub may take a few minutes to serve newly committed raw data.
Network or data errors are displayed rather than silently loading a local copy.
The recent log identifies `LIVE`, `OPEN`, and `CLOSE` observations. Opening and
closing records may appear later than their market timestamps; holidays and
early closes follow the Toronto exchange calendar. Historical recovery never
sends old alerts or changes your holding.

### One-time migration from the old Windows monitor

On the Windows machine that previously ran the collector, stop it and remove
its scheduled task in an Administrator terminal:

```powershell
schtasks /end /tn "XSTvsXQQ_Monitor"
schtasks /delete /tn "XSTvsXQQ_Monitor" /f
```

If the monitor was started manually, stop that process with Ctrl+C as well.
An absent or inactive task can report that there is nothing to stop.
The collector no longer supports a local loop, popup, lock, git push, or `.env`.
Its command-line entrypoint rejects execution outside GitHub Actions.

## Streamlit Cloud
Deploy this repository's `main` branch on Streamlit Community Cloud using
`app.py` (or `streamlit_app.py`) as the entrypoint. Existing deployments using
`src/dashboard.py` are also supported. Keep both GitHub Actions
workflows enabled. Configure the email secrets in GitHub, not on a computer.
See [monitor documentation](docs/monitor.md) for secret names, position fields,
schedule limitations, and troubleshooting. No new Streamlit secrets are required.

## XUT research pilot

The **ETF Research** tab provides an XUT/XQQ CAD pilot and an XST/XQQ
CAD reference. XUT is Canadian utilities, not consumer staples, and replaces
the earlier XLP pilot. It follows the original raw-close +/-3% and +/-5% switching
method, not the live asymmetric alerts. Three daily histories, coverage/source
metadata, curves, switch logs and a [research report](docs/etf_replacement_research.md)
are generated with `python -m src.etf_research` and refreshed by the existing
historical-data workflow. Results use hypothetical 10,000 starting capital,
exclude dividends/costs, and explicitly flag raw share-price/split limitations.
The live monitor and real holdings are not modified. Other candidates are deferred.

## Development and tests

Development tools are optional; they are not needed to operate the hosted app.
Install dependencies with `pip install -r requirements.txt`, then run
`python -m unittest discover -s tests`.

## Monitor Delta Formula
The live dashboard and alerts use a holding-relative percentage spread:

Delta_% = ((Price_held - Price_other) / ((Price_XST + Price_XQQ) / 2)) * 100

While holding XQQ, delta is XQQ minus XST (negative when XQQ is cheaper).
Alerts trigger at +7% for XQQ or +11.5% for XST. Persisted logs and
historical theory retain the fixed XST-minus-XQQ convention.

Details: [docs/monitor.md](docs/monitor.md)

## Dashboard Tabs
The web dashboard includes:
- `Live Monitor` tab for real-time prices/delta/logs
- `Since Last Switch` tab for switched vs no-switch comparison, a GitHub edit link, and `Switch edge ($)` output
- `Switch History` tab for recorded trades, quantities, execution prices, and cash added or left over before fees
  plus an equal-capital comparison since the first switch against XQQ-only,
  XST-only, and unrebalanced 50/50 buy-and-hold portfolios.

Worked example: see the **Dashboard Tabs (Web Page)** section in [docs/monitor.md](docs/monitor.md).

Updated chart (last 2 years): [src/delta_last2y_graph.png](src/delta_last2y_graph.png)
