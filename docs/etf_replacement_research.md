# XUT replacement research: original-method pilot

Data cutoff: **2026-12-01**. Retrieved: 2026-12-01T22:09:03.801727+00:00.

## Method

Original method: premium = (defensive ETF Close - Nasdaq Close) / Nasdaq Close * 100; thresholds +/-3% and +/-5%; start in the defensive ETF; switch only to the opposite ETF. Defensive means XUT (utilities) in the pilot and XST (consumer staples) in the reference. Earn each day's return in the previous holding, then execute at that day's close. Initial capital 10,000 in each pair's own currency; fractional shares; unrebalanced 50/50 benchmark. No dividends, fees, slippage or taxes. Signals and executions at the same close are optimistic and not guaranteed executable.

## Critical limitations

Raw share-price differences are not valuations. Share denominations and splits can dominate signals; Yahoo Close is not dividend-adjusted but is normally split-restated, not historical as-traded prices. No rebasing or reconstruction of as-traded prices is used. Zero-switch results are retained. Both XUT/XQQ and XST/XQQ use CAD prices, without FX conversion. XUT is a utilities sector fund, not a like-for-like consumer staples replacement. Correlations use daily returns, not price levels. Historical performance cannot establish the best future investment. XUT replaces the earlier XLP pilot; selecting a new fund after seeing XLP's results introduces selection bias. IYK, KXI, FSTA and VDC remain deferred.

## Results

| Pair / currency | Years | Threshold | Strategy | Return | CAGR | Max drawdown | Switches | Excess vs 50/50 (pp) |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Switching | 62.10% | 10.14% | -28.72% | 6 | +16.26 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Defensive only | 30.60% | 5.49% | -32.21% | 0 | -15.23 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Nasdaq only | 61.06% | 10.00% | -36.08% | 0 | +15.23 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | 50/50 | 45.83% | 7.84% | -24.82% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Switching | 67.30% | 10.84% | -22.83% | 4 | +21.47 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Defensive only | 30.60% | 5.49% | -32.21% | 0 | -15.23 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Nasdaq only | 61.06% | 10.00% | -36.08% | 0 | +15.23 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | 50/50 | 45.83% | 7.84% | -24.82% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Switching | 33.08% | 15.39% | -12.73% | 0 | +3.94 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Defensive only | 33.08% | 15.39% | -12.73% | 0 | +3.94 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Nasdaq only | 25.21% | 11.92% | -22.81% | 0 | -3.94 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | 50/50 | 29.14% | 13.67% | -13.92% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Switching | 33.08% | 15.39% | -12.73% | 0 | +3.94 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Defensive only | 33.08% | 15.39% | -12.73% | 0 | +3.94 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Nasdaq only | 25.21% | 11.92% | -22.81% | 0 | -3.94 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | 50/50 | 29.14% | 13.67% | -13.92% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Switching | 210.68% | 25.45% | -30.65% | 13 | +133.66 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Defensive only | 92.99% | 14.06% | -10.72% | 0 | +15.96 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Nasdaq only | 61.06% | 10.00% | -36.08% | 0 | -15.96 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | 50/50 | 77.03% | 12.10% | -18.32% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Switching | 226.16% | 26.68% | -30.65% | 9 | +149.13 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Defensive only | 92.99% | 14.06% | -10.72% | 0 | +15.96 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Nasdaq only | 61.06% | 10.00% | -36.08% | 0 | -15.96 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | 50/50 | 77.03% | 12.10% | -18.32% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Switching | 88.11% | 37.24% | -18.04% | 11 | +62.53 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Defensive only | 25.95% | 12.26% | -10.72% | 0 | +0.37 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Nasdaq only | 25.21% | 11.92% | -22.81% | 0 | -0.37 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | 50/50 | 25.58% | 12.09% | -13.30% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Switching | 64.82% | 28.45% | -16.99% | 5 | +39.24 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Defensive only | 25.95% | 12.26% | -10.72% | 0 | +0.37 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Nasdaq only | 25.21% | 11.92% | -22.81% | 0 | -0.37 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | 50/50 | 25.58% | 12.09% | -13.30% | 0 | +0.00 |

## Assessment

- 5y at +/-3%: **6 switches**, return **+62.10%**, excess vs 50/50 **+16.26 pp**.
- 5y at +/-5%: **4 switches**, return **+67.30%**, excess vs 50/50 **+21.47 pp**.
- 2y at +/-3%: **0 switches**, return **+33.08%**, excess vs 50/50 **+3.94 pp**.
- 2y at +/-5%: **0 switches**, return **+33.08%**, excess vs 50/50 **+3.94 pp**.

Assess both thresholds and windows together, including drawdown and excess returns. Any observed advantage is specific to these raw price levels and same-close assumptions; it does not establish a robust or directly executable XST replacement. Some scenarios have no switches and simply hold XUT; earlier switches do not establish ongoing switching activity. XUT switching underperforms the XST/XQQ switching reference in every tested scenario.

XUT replaces the earlier XLP pilot. Both pairs now use CAD and retain XQQ; live holdings and alerts are unchanged. Other candidates remain deferred.

## Data coverage, liquidity and return correlations

- **XUT.TO (CAD)**: 2021-12-01 to 2026-12-01; 1255 sessions; 0 missing; 30-day average volume 647,025 shares / 23,857,979 CAD traded; 90-day averages 523,710 shares / 18,688,615 CAD. Provider-reported split events: [{"date": "2021-12-30", "ratio": 0.983}].
  iShares S&P/TSX Capped Utilities Index ETF; Canadian utilities, not consumer staples; inception 2011-04-12. [Issuer](https://www.blackrock.com/ca/investors/en/literature/fact-sheet/xut-ishares-s-p-tsx-capped-utilities-index-etf-fund-fact-sheet-en-ca.pdf).
- **XST.TO (CAD)**: 2021-12-01 to 2026-12-01; 1255 sessions; 0 missing; 30-day average volume 58,265 shares / 4,050,369 CAD traded; 90-day averages 33,792 shares / 2,286,147 CAD. Provider-reported split events: [{"date": "2021-12-30", "ratio": 0.988}, {"date": "2024-08-09", "ratio": 2.0}, {"date": "2024-12-30", "ratio": 0.967}].
  Canadian consumer staples reference. [Issuer](https://www.blackrock.com/ca/investors/en/products/239840/ishares-sptsx-capped-consumer-staples-index-etf).
- **XQQ.TO (CAD)**: 2021-12-01 to 2026-12-01; 1255 sessions; 0 missing; 30-day average volume 412,219 shares / 27,072,413 CAD traded; 90-day averages 298,790 shares / 20,838,500 CAD. Provider-reported split events: [{"date": "2021-12-30", "ratio": 0.965}, {"date": "2024-08-09", "ratio": 3.0}].
  Nasdaq-100 CAD-hedged reference. [Issuer](https://www.blackrock.com/ca/investors/en/products/239698/ishares-nasdaq-100-index-etf-cadhedged-fund).
- XUT.TO/XQQ.TO, 5y: 2021-12-01 to 2026-12-01, 1255 paired sessions; return correlation 0.2427; last-year correlation -0.0742 (252 returns).
- XUT.TO/XQQ.TO, 2y: 2024-12-02 to 2026-12-01, 502 paired sessions; return correlation 0.1530; last-year correlation -0.0742 (252 returns).
- XST.TO/XQQ.TO, 5y: 2021-12-01 to 2026-12-01, 1255 paired sessions; return correlation 0.1781; last-year correlation -0.1866 (252 returns).
- XST.TO/XQQ.TO, 2y: 2024-12-02 to 2026-12-01, 502 paired sessions; return correlation -0.0469; last-year correlation -0.1866 (252 returns).

## Reproducibility

Provider: Yahoo Finance via yfinance 1.8.0; auto_adjust=False, actions=True. Each pair uses common observed sessions, without forward filling. Both pairs use CAD with the same XQQ series and cutoff; no FX conversion is applied.
CSV files preserve provider precision; Adj Close and actions are exported for audit but do not drive returns.
Manifest: [coverage and SHA-256 hashes](../src/etf_research_manifest.json). Daily data source: Yahoo Finance, accessed through yfinance. [Provider price-adjustment explanation](https://help.yahoo.com/kb/SLN28256.html).
Method reference: [original strategy document](./XST_XQQ_Switch_Strategy_v1.0_2026-04-17.docx).
Rerun: `python -m src.etf_research`. No account values, holdings or email alerts are used.
