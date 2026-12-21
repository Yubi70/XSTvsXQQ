# XUT replacement research: original-method pilot

Data cutoff: **2026-12-21**. Retrieved: 2026-12-21T22:06:10.951189+00:00.

## Method

Original method: premium = (defensive ETF Close - Nasdaq Close) / Nasdaq Close * 100; thresholds +/-3% and +/-5%; start in the defensive ETF; switch only to the opposite ETF. Defensive means XUT (utilities) in the pilot and XST (consumer staples) in the reference. Earn each day's return in the previous holding, then execute at that day's close. Initial capital 10,000 in each pair's own currency; fractional shares; unrebalanced 50/50 benchmark. No dividends, fees, slippage or taxes. Signals and executions at the same close are optimistic and not guaranteed executable.

## Critical limitations

Raw share-price differences are not valuations. Share denominations and splits can dominate signals; Yahoo Close is not dividend-adjusted but is normally split-restated, not historical as-traded prices. No rebasing or reconstruction of as-traded prices is used. Zero-switch results are retained. Both XUT/XQQ and XST/XQQ use CAD prices, without FX conversion. XUT is a utilities sector fund, not a like-for-like consumer staples replacement. Correlations use daily returns, not price levels. Historical performance cannot establish the best future investment. XUT replaces the earlier XLP pilot; selecting a new fund after seeing XLP's results introduces selection bias. IYK, KXI, FSTA and VDC remain deferred.

## Results

| Pair / currency | Years | Threshold | Strategy | Return | CAGR | Max drawdown | Switches | Excess vs 50/50 (pp) |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Switching | 59.99% | 9.86% | -28.72% | 6 | +14.50 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Defensive only | 28.90% | 5.21% | -32.21% | 0 | -16.58 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Nasdaq only | 62.07% | 10.14% | -36.08% | 0 | +16.58 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | 50/50 | 45.49% | 7.79% | -25.05% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Switching | 65.12% | 10.55% | -22.83% | 4 | +19.64 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Defensive only | 28.90% | 5.21% | -32.21% | 0 | -16.58 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Nasdaq only | 62.07% | 10.14% | -36.08% | 0 | +16.58 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | 50/50 | 45.49% | 7.79% | -25.05% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Switching | 42.41% | 19.41% | -12.73% | 0 | +8.72 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Defensive only | 42.41% | 19.41% | -12.73% | 0 | +8.72 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Nasdaq only | 24.98% | 11.84% | -22.72% | 0 | -8.72 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | 50/50 | 33.69% | 15.68% | -12.83% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Switching | 42.41% | 19.41% | -12.73% | 0 | +8.72 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Defensive only | 42.41% | 19.41% | -12.73% | 0 | +8.72 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Nasdaq only | 24.98% | 11.84% | -22.72% | 0 | -8.72 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | 50/50 | 33.69% | 15.68% | -12.83% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Switching | 193.63% | 24.04% | -30.65% | 13 | +122.84 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Defensive only | 79.53% | 12.42% | -10.72% | 0 | +8.73 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Nasdaq only | 62.07% | 10.14% | -36.08% | 0 | -8.73 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | 50/50 | 70.80% | 11.30% | -18.85% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Switching | 208.26% | 25.26% | -30.65% | 9 | +137.46 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Defensive only | 79.53% | 12.42% | -10.72% | 0 | +8.73 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Nasdaq only | 62.07% | 10.14% | -36.08% | 0 | -8.73 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | 50/50 | 70.80% | 11.30% | -18.85% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Switching | 89.88% | 37.95% | -18.04% | 11 | +64.49 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Defensive only | 25.81% | 12.21% | -10.72% | 0 | +0.42 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Nasdaq only | 24.98% | 11.84% | -22.72% | 0 | -0.42 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | 50/50 | 25.39% | 12.02% | -12.07% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Switching | 67.27% | 29.45% | -15.56% | 5 | +41.87 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Defensive only | 25.81% | 12.21% | -10.72% | 0 | +0.42 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Nasdaq only | 24.98% | 11.84% | -22.72% | 0 | -0.42 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | 50/50 | 25.39% | 12.02% | -12.07% | 0 | +0.00 |

## Assessment

- 5y at +/-3%: **6 switches**, return **+59.99%**, excess vs 50/50 **+14.50 pp**.
- 5y at +/-5%: **4 switches**, return **+65.12%**, excess vs 50/50 **+19.64 pp**.
- 2y at +/-3%: **0 switches**, return **+42.41%**, excess vs 50/50 **+8.72 pp**.
- 2y at +/-5%: **0 switches**, return **+42.41%**, excess vs 50/50 **+8.72 pp**.

Assess both thresholds and windows together, including drawdown and excess returns. Any observed advantage is specific to these raw price levels and same-close assumptions; it does not establish a robust or directly executable XST replacement. Some scenarios have no switches and simply hold XUT; earlier switches do not establish ongoing switching activity. XUT switching underperforms the XST/XQQ switching reference in every tested scenario.

XUT replaces the earlier XLP pilot. Both pairs now use CAD and retain XQQ; live holdings and alerts are unchanged. Other candidates remain deferred.

## Data coverage, liquidity and return correlations

- **XUT.TO (CAD)**: 2021-12-21 to 2026-12-21; 1255 sessions; 0 missing; 30-day average volume 599,110 shares / 23,100,564 CAD traded; 90-day averages 543,892 shares / 19,686,319 CAD. Provider-reported split events: [{"date": "2021-12-30", "ratio": 0.983}].
  iShares S&P/TSX Capped Utilities Index ETF; Canadian utilities, not consumer staples; inception 2011-04-12. [Issuer](https://www.blackrock.com/ca/investors/en/literature/fact-sheet/xut-ishares-s-p-tsx-capped-utilities-index-etf-fund-fact-sheet-en-ca.pdf).
- **XST.TO (CAD)**: 2021-12-21 to 2026-12-21; 1255 sessions; 0 missing; 30-day average volume 78,729 shares / 5,500,604 CAD traded; 90-day averages 42,350 shares / 2,890,022 CAD. Provider-reported split events: [{"date": "2021-12-30", "ratio": 0.988}, {"date": "2024-08-09", "ratio": 2.0}, {"date": "2024-12-30", "ratio": 0.967}].
  Canadian consumer staples reference. [Issuer](https://www.blackrock.com/ca/investors/en/products/239840/ishares-sptsx-capped-consumer-staples-index-etf).
- **XQQ.TO (CAD)**: 2021-12-21 to 2026-12-21; 1255 sessions; 0 missing; 30-day average volume 435,859 shares / 28,119,717 CAD traded; 90-day averages 325,269 shares / 22,399,791 CAD. Provider-reported split events: [{"date": "2021-12-30", "ratio": 0.965}, {"date": "2024-08-09", "ratio": 3.0}].
  Nasdaq-100 CAD-hedged reference. [Issuer](https://www.blackrock.com/ca/investors/en/products/239698/ishares-nasdaq-100-index-etf-cadhedged-fund).
- XUT.TO/XQQ.TO, 5y: 2021-12-21 to 2026-12-21, 1255 paired sessions; return correlation 0.2358; last-year correlation -0.0855 (251 returns).
- XUT.TO/XQQ.TO, 2y: 2024-12-23 to 2026-12-21, 501 paired sessions; return correlation 0.1252; last-year correlation -0.0855 (251 returns).
- XST.TO/XQQ.TO, 5y: 2021-12-21 to 2026-12-21, 1255 paired sessions; return correlation 0.1734; last-year correlation -0.1877 (251 returns).
- XST.TO/XQQ.TO, 2y: 2024-12-23 to 2026-12-21, 501 paired sessions; return correlation -0.0541; last-year correlation -0.1877 (251 returns).

## Reproducibility

Provider: Yahoo Finance via yfinance 1.9.0; auto_adjust=False, actions=True. Each pair uses common observed sessions, without forward filling. Both pairs use CAD with the same XQQ series and cutoff; no FX conversion is applied.
CSV files preserve provider precision; Adj Close and actions are exported for audit but do not drive returns.
Manifest: [coverage and SHA-256 hashes](../src/etf_research_manifest.json). Daily data source: Yahoo Finance, accessed through yfinance. [Provider price-adjustment explanation](https://help.yahoo.com/kb/SLN28256.html).
Method reference: [original strategy document](./XST_XQQ_Switch_Strategy_v1.0_2026-04-17.docx).
Rerun: `python -m src.etf_research`. No account values, holdings or email alerts are used.
