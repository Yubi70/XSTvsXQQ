# XUT replacement research: original-method pilot

Data cutoff: **2026-12-10**. Retrieved: 2026-12-10T22:08:01.029268+00:00.

## Method

Original method: premium = (defensive ETF Close - Nasdaq Close) / Nasdaq Close * 100; thresholds +/-3% and +/-5%; start in the defensive ETF; switch only to the opposite ETF. Defensive means XUT (utilities) in the pilot and XST (consumer staples) in the reference. Earn each day's return in the previous holding, then execute at that day's close. Initial capital 10,000 in each pair's own currency; fractional shares; unrebalanced 50/50 benchmark. No dividends, fees, slippage or taxes. Signals and executions at the same close are optimistic and not guaranteed executable.

## Critical limitations

Raw share-price differences are not valuations. Share denominations and splits can dominate signals; Yahoo Close is not dividend-adjusted but is normally split-restated, not historical as-traded prices. No rebasing or reconstruction of as-traded prices is used. Zero-switch results are retained. Both XUT/XQQ and XST/XQQ use CAD prices, without FX conversion. XUT is a utilities sector fund, not a like-for-like consumer staples replacement. Correlations use daily returns, not price levels. Historical performance cannot establish the best future investment. XUT replaces the earlier XLP pilot; selecting a new fund after seeing XLP's results introduces selection bias. IYK, KXI, FSTA and VDC remain deferred.

## Results

| Pair / currency | Years | Threshold | Strategy | Return | CAGR | Max drawdown | Switches | Excess vs 50/50 (pp) |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Switching | 66.76% | 10.77% | -28.72% | 6 | +25.74 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Defensive only | 34.36% | 6.09% | -32.21% | 0 | -6.66 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Nasdaq only | 47.68% | 8.11% | -36.08% | 0 | +6.66 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | 50/50 | 41.02% | 7.12% | -24.71% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Switching | 72.11% | 11.47% | -22.83% | 4 | +31.09 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Defensive only | 34.36% | 6.09% | -32.21% | 0 | -6.66 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Nasdaq only | 47.68% | 8.11% | -36.08% | 0 | +6.66 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | 50/50 | 41.02% | 7.12% | -24.71% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Switching | 39.60% | 18.17% | -12.73% | 0 | +11.29 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Defensive only | 39.60% | 18.17% | -12.73% | 0 | +11.29 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Nasdaq only | 17.01% | 8.18% | -22.81% | 0 | -11.29 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | 50/50 | 28.31% | 13.28% | -13.07% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Switching | 39.60% | 18.17% | -12.73% | 0 | +11.29 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Defensive only | 39.60% | 18.17% | -12.73% | 0 | +11.29 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Nasdaq only | 17.01% | 8.18% | -22.81% | 0 | -11.29 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | 50/50 | 28.31% | 13.28% | -13.07% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Switching | 181.76% | 23.02% | -30.65% | 13 | +115.17 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Defensive only | 85.50% | 13.16% | -10.72% | 0 | +18.91 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Nasdaq only | 47.68% | 8.11% | -36.08% | 0 | -18.91 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | 50/50 | 66.59% | 10.75% | -18.42% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Switching | 195.79% | 24.23% | -30.65% | 9 | +129.21 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Defensive only | 85.50% | 13.16% | -10.72% | 0 | +18.91 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Nasdaq only | 47.68% | 8.11% | -36.08% | 0 | -18.91 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | 50/50 | 66.59% | 10.75% | -18.42% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Switching | 75.80% | 32.62% | -18.04% | 11 | +55.07 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Defensive only | 24.46% | 11.57% | -10.72% | 0 | +3.72 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Nasdaq only | 17.01% | 8.18% | -22.81% | 0 | -3.72 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | 50/50 | 20.74% | 9.89% | -13.31% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Switching | 53.68% | 23.98% | -16.70% | 5 | +32.94 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Defensive only | 24.46% | 11.57% | -10.72% | 0 | +3.72 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Nasdaq only | 17.01% | 8.18% | -22.81% | 0 | -3.72 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | 50/50 | 20.74% | 9.89% | -13.31% | 0 | +0.00 |

## Assessment

- 5y at +/-3%: **6 switches**, return **+66.76%**, excess vs 50/50 **+25.74 pp**.
- 5y at +/-5%: **4 switches**, return **+72.11%**, excess vs 50/50 **+31.09 pp**.
- 2y at +/-3%: **0 switches**, return **+39.60%**, excess vs 50/50 **+11.29 pp**.
- 2y at +/-5%: **0 switches**, return **+39.60%**, excess vs 50/50 **+11.29 pp**.

Assess both thresholds and windows together, including drawdown and excess returns. Any observed advantage is specific to these raw price levels and same-close assumptions; it does not establish a robust or directly executable XST replacement. Some scenarios have no switches and simply hold XUT; earlier switches do not establish ongoing switching activity. XUT switching underperforms the XST/XQQ switching reference in every tested scenario.

XUT replaces the earlier XLP pilot. Both pairs now use CAD and retain XQQ; live holdings and alerts are unchanged. Other candidates remain deferred.

## Data coverage, liquidity and return correlations

- **XUT.TO (CAD)**: 2021-12-10 to 2026-12-10; 1255 sessions; 0 missing; 30-day average volume 621,069 shares / 23,560,651 CAD traded; 90-day averages 550,333 shares / 19,787,870 CAD. Provider-reported split events: [{"date": "2021-12-30", "ratio": 0.983}].
  iShares S&P/TSX Capped Utilities Index ETF; Canadian utilities, not consumer staples; inception 2011-04-12. [Issuer](https://www.blackrock.com/ca/investors/en/literature/fact-sheet/xut-ishares-s-p-tsx-capped-utilities-index-etf-fund-fact-sheet-en-ca.pdf).
- **XST.TO (CAD)**: 2021-12-10 to 2026-12-10; 1255 sessions; 0 missing; 30-day average volume 70,836 shares / 4,943,811 CAD traded; 90-day averages 39,071 shares / 2,657,090 CAD. Provider-reported split events: [{"date": "2021-12-30", "ratio": 0.988}, {"date": "2024-08-09", "ratio": 2.0}, {"date": "2024-12-30", "ratio": 0.967}].
  Canadian consumer staples reference. [Issuer](https://www.blackrock.com/ca/investors/en/products/239840/ishares-sptsx-capped-consumer-staples-index-etf).
- **XQQ.TO (CAD)**: 2021-12-10 to 2026-12-10; 1255 sessions; 0 missing; 30-day average volume 462,645 shares / 30,070,090 CAD traded; 90-day averages 309,831 shares / 21,479,422 CAD. Provider-reported split events: [{"date": "2021-12-30", "ratio": 0.965}, {"date": "2024-08-09", "ratio": 3.0}].
  Nasdaq-100 CAD-hedged reference. [Issuer](https://www.blackrock.com/ca/investors/en/products/239698/ishares-nasdaq-100-index-etf-cadhedged-fund).
- XUT.TO/XQQ.TO, 5y: 2021-12-10 to 2026-12-10, 1255 paired sessions; return correlation 0.2381; last-year correlation -0.0782 (252 returns).
- XUT.TO/XQQ.TO, 2y: 2024-12-10 to 2026-12-10, 503 paired sessions; return correlation 0.1432; last-year correlation -0.0782 (252 returns).
- XST.TO/XQQ.TO, 5y: 2021-12-10 to 2026-12-10, 1255 paired sessions; return correlation 0.1769; last-year correlation -0.1870 (252 returns).
- XST.TO/XQQ.TO, 2y: 2024-12-10 to 2026-12-10, 503 paired sessions; return correlation -0.0495; last-year correlation -0.1870 (252 returns).

## Reproducibility

Provider: Yahoo Finance via yfinance 1.8.0; auto_adjust=False, actions=True. Each pair uses common observed sessions, without forward filling. Both pairs use CAD with the same XQQ series and cutoff; no FX conversion is applied.
CSV files preserve provider precision; Adj Close and actions are exported for audit but do not drive returns.
Manifest: [coverage and SHA-256 hashes](../src/etf_research_manifest.json). Daily data source: Yahoo Finance, accessed through yfinance. [Provider price-adjustment explanation](https://help.yahoo.com/kb/SLN28256.html).
Method reference: [original strategy document](./XST_XQQ_Switch_Strategy_v1.0_2026-04-17.docx).
Rerun: `python -m src.etf_research`. No account values, holdings or email alerts are used.
