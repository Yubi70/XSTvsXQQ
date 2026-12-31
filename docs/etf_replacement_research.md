# XUT replacement research: original-method pilot

Data cutoff: **2026-12-31**. Retrieved: 2026-12-31T22:05:50.386838+00:00.

## Method

Original method: premium = (defensive ETF Close - Nasdaq Close) / Nasdaq Close * 100; thresholds +/-3% and +/-5%; start in the defensive ETF; switch only to the opposite ETF. Defensive means XUT (utilities) in the pilot and XST (consumer staples) in the reference. Earn each day's return in the previous holding, then execute at that day's close. Initial capital 10,000 in each pair's own currency; fractional shares; unrebalanced 50/50 benchmark. No dividends, fees, slippage or taxes. Signals and executions at the same close are optimistic and not guaranteed executable.

## Critical limitations

Raw share-price differences are not valuations. Share denominations and splits can dominate signals; Yahoo Close is not dividend-adjusted but is normally split-restated, not historical as-traded prices. No rebasing or reconstruction of as-traded prices is used. Zero-switch results are retained. Both XUT/XQQ and XST/XQQ use CAD prices, without FX conversion. XUT is a utilities sector fund, not a like-for-like consumer staples replacement. Correlations use daily returns, not price levels. Historical performance cannot establish the best future investment. XUT replaces the earlier XLP pilot; selecting a new fund after seeing XLP's results introduces selection bias. IYK, KXI, FSTA and VDC remain deferred.

## Results

| Pair / currency | Years | Threshold | Strategy | Return | CAGR | Max drawdown | Switches | Excess vs 50/50 (pp) |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Switching | 60.83% | 9.97% | -28.72% | 6 | +18.84 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Defensive only | 29.59% | 5.32% | -32.21% | 0 | -12.41 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Nasdaq only | 54.41% | 9.08% | -35.39% | 0 | +12.41 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | 50/50 | 42.00% | 7.27% | -24.60% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Switching | 66.00% | 10.67% | -22.83% | 4 | +24.00 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Defensive only | 29.59% | 5.32% | -32.21% | 0 | -12.41 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Nasdaq only | 54.41% | 9.08% | -35.39% | 0 | +12.41 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | 50/50 | 42.00% | 7.27% | -24.60% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Switching | 44.90% | 20.39% | -12.73% | 0 | +10.23 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Defensive only | 44.90% | 20.39% | -12.73% | 0 | +10.23 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Nasdaq only | 24.43% | 11.56% | -22.72% | 0 | -10.23 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | 50/50 | 34.66% | 16.06% | -12.93% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Switching | 44.90% | 20.39% | -12.73% | 0 | +10.23 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Defensive only | 44.90% | 20.39% | -12.73% | 0 | +10.23 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Nasdaq only | 24.43% | 11.56% | -22.72% | 0 | -10.23 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | 50/50 | 34.66% | 16.06% | -12.93% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Switching | 183.21% | 23.15% | -30.65% | 13 | +115.62 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Defensive only | 80.76% | 12.57% | -10.72% | 0 | +13.18 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Nasdaq only | 54.41% | 9.08% | -35.39% | 0 | -13.18 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | 50/50 | 67.59% | 10.88% | -18.12% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Switching | 197.32% | 24.35% | -30.65% | 9 | +129.73 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Defensive only | 80.76% | 12.57% | -10.72% | 0 | +13.18 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Nasdaq only | 54.41% | 9.08% | -35.39% | 0 | -13.18 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | 50/50 | 67.59% | 10.88% | -18.12% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Switching | 86.95% | 36.76% | -18.04% | 11 | +60.08 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Defensive only | 29.31% | 13.72% | -10.72% | 0 | +2.44 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Nasdaq only | 24.43% | 11.56% | -22.72% | 0 | -2.44 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | 50/50 | 26.87% | 12.65% | -11.16% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Switching | 64.69% | 28.35% | -15.56% | 5 | +37.82 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Defensive only | 29.31% | 13.72% | -10.72% | 0 | +2.44 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Nasdaq only | 24.43% | 11.56% | -22.72% | 0 | -2.44 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | 50/50 | 26.87% | 12.65% | -11.16% | 0 | +0.00 |

## Assessment

- 5y at +/-3%: **6 switches**, return **+60.83%**, excess vs 50/50 **+18.84 pp**.
- 5y at +/-5%: **4 switches**, return **+66.00%**, excess vs 50/50 **+24.00 pp**.
- 2y at +/-3%: **0 switches**, return **+44.90%**, excess vs 50/50 **+10.23 pp**.
- 2y at +/-5%: **0 switches**, return **+44.90%**, excess vs 50/50 **+10.23 pp**.

Assess both thresholds and windows together, including drawdown and excess returns. Any observed advantage is specific to these raw price levels and same-close assumptions; it does not establish a robust or directly executable XST replacement. Some scenarios have no switches and simply hold XUT; earlier switches do not establish ongoing switching activity. XUT switching underperforms the XST/XQQ switching reference in every tested scenario.

XUT replaces the earlier XLP pilot. Both pairs now use CAD and retain XQQ; live holdings and alerts are unchanged. Other candidates remain deferred.

## Data coverage, liquidity and return correlations

- **XUT.TO (CAD)**: 2021-12-31 to 2026-12-31; 1255 sessions; 0 missing; 30-day average volume 578,614 shares / 22,559,056 CAD traded; 90-day averages 538,859 shares / 19,612,647 CAD. Provider-reported split events: [].
  iShares S&P/TSX Capped Utilities Index ETF; Canadian utilities, not consumer staples; inception 2011-04-12. [Issuer](https://www.blackrock.com/ca/investors/en/literature/fact-sheet/xut-ishares-s-p-tsx-capped-utilities-index-etf-fund-fact-sheet-en-ca.pdf).
- **XST.TO (CAD)**: 2021-12-31 to 2026-12-31; 1255 sessions; 0 missing; 30-day average volume 77,898 shares / 5,446,840 CAD traded; 90-day averages 42,666 shares / 2,922,033 CAD. Provider-reported split events: [{"date": "2024-08-09", "ratio": 2.0}, {"date": "2024-12-30", "ratio": 0.967}].
  Canadian consumer staples reference. [Issuer](https://www.blackrock.com/ca/investors/en/products/239840/ishares-sptsx-capped-consumer-staples-index-etf).
- **XQQ.TO (CAD)**: 2021-12-31 to 2026-12-31; 1255 sessions; 0 missing; 30-day average volume 422,087 shares / 27,195,015 CAD traded; 90-day averages 334,353 shares / 22,973,602 CAD. Provider-reported split events: [{"date": "2024-08-09", "ratio": 3.0}].
  Nasdaq-100 CAD-hedged reference. [Issuer](https://www.blackrock.com/ca/investors/en/products/239698/ishares-nasdaq-100-index-etf-cadhedged-fund).
- XUT.TO/XQQ.TO, 5y: 2021-12-31 to 2026-12-31, 1255 paired sessions; return correlation 0.2356; last-year correlation -0.0798 (252 returns).
- XUT.TO/XQQ.TO, 2y: 2024-12-31 to 2026-12-31, 503 paired sessions; return correlation 0.1244; last-year correlation -0.0798 (252 returns).
- XST.TO/XQQ.TO, 5y: 2021-12-31 to 2026-12-31, 1255 paired sessions; return correlation 0.1726; last-year correlation -0.1834 (252 returns).
- XST.TO/XQQ.TO, 2y: 2024-12-31 to 2026-12-31, 503 paired sessions; return correlation -0.0554; last-year correlation -0.1834 (252 returns).

## Reproducibility

Provider: Yahoo Finance via yfinance 1.9.0; auto_adjust=False, actions=True. Each pair uses common observed sessions, without forward filling. Both pairs use CAD with the same XQQ series and cutoff; no FX conversion is applied.
CSV files preserve provider precision; Adj Close and actions are exported for audit but do not drive returns.
Manifest: [coverage and SHA-256 hashes](../src/etf_research_manifest.json). Daily data source: Yahoo Finance, accessed through yfinance. [Provider price-adjustment explanation](https://help.yahoo.com/kb/SLN28256.html).
Method reference: [original strategy document](./XST_XQQ_Switch_Strategy_v1.0_2026-04-17.docx).
Rerun: `python -m src.etf_research`. No account values, holdings or email alerts are used.
