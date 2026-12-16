# XUT replacement research: original-method pilot

Data cutoff: **2026-12-16**. Retrieved: 2026-12-16T22:06:19.932857+00:00.

## Method

Original method: premium = (defensive ETF Close - Nasdaq Close) / Nasdaq Close * 100; thresholds +/-3% and +/-5%; start in the defensive ETF; switch only to the opposite ETF. Defensive means XUT (utilities) in the pilot and XST (consumer staples) in the reference. Earn each day's return in the previous holding, then execute at that day's close. Initial capital 10,000 in each pair's own currency; fractional shares; unrebalanced 50/50 benchmark. No dividends, fees, slippage or taxes. Signals and executions at the same close are optimistic and not guaranteed executable.

## Critical limitations

Raw share-price differences are not valuations. Share denominations and splits can dominate signals; Yahoo Close is not dividend-adjusted but is normally split-restated, not historical as-traded prices. No rebasing or reconstruction of as-traded prices is used. Zero-switch results are retained. Both XUT/XQQ and XST/XQQ use CAD prices, without FX conversion. XUT is a utilities sector fund, not a like-for-like consumer staples replacement. Correlations use daily returns, not price levels. Historical performance cannot establish the best future investment. XUT replaces the earlier XLP pilot; selecting a new fund after seeing XLP's results introduces selection bias. IYK, KXI, FSTA and VDC remain deferred.

## Results

| Pair / currency | Years | Threshold | Strategy | Return | CAGR | Max drawdown | Switches | Excess vs 50/50 (pp) |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Switching | 61.79% | 10.10% | -28.72% | 6 | +20.00 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Defensive only | 30.36% | 5.45% | -32.21% | 0 | -11.43 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Nasdaq only | 53.23% | 8.91% | -36.08% | 0 | +11.43 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | 50/50 | 41.79% | 7.23% | -24.99% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Switching | 66.98% | 10.80% | -22.83% | 4 | +25.19 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Defensive only | 30.36% | 5.45% | -32.21% | 0 | -11.43 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Nasdaq only | 53.23% | 8.91% | -36.08% | 0 | +11.43 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | 50/50 | 41.79% | 7.23% | -24.99% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Switching | 41.45% | 18.95% | -12.73% | 0 | +13.65 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Defensive only | 41.45% | 18.95% | -12.73% | 0 | +13.65 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Nasdaq only | 14.15% | 6.85% | -22.81% | 0 | -13.65 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | 50/50 | 27.80% | 13.06% | -12.79% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Switching | 41.45% | 18.95% | -12.73% | 0 | +13.65 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Defensive only | 41.45% | 18.95% | -12.73% | 0 | +13.65 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Nasdaq only | 14.15% | 6.85% | -22.81% | 0 | -13.65 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | 50/50 | 27.80% | 13.06% | -12.79% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Switching | 181.14% | 22.97% | -30.65% | 13 | +113.42 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Defensive only | 82.21% | 12.75% | -10.72% | 0 | +14.49 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Nasdaq only | 53.23% | 8.91% | -36.08% | 0 | -14.49 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | 50/50 | 67.72% | 10.90% | -18.74% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Switching | 195.14% | 24.17% | -30.65% | 9 | +127.42 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Defensive only | 82.21% | 12.75% | -10.72% | 0 | +14.49 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Nasdaq only | 53.23% | 8.91% | -36.08% | 0 | -14.49 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | 50/50 | 67.72% | 10.90% | -18.74% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Switching | 76.30% | 32.80% | -18.04% | 11 | +57.35 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Defensive only | 23.75% | 11.25% | -10.72% | 0 | +4.80 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Nasdaq only | 14.15% | 6.85% | -22.81% | 0 | -4.80 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | 50/50 | 18.95% | 9.07% | -13.15% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Switching | 55.21% | 24.60% | -16.27% | 5 | +36.26 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Defensive only | 23.75% | 11.25% | -10.72% | 0 | +4.80 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Nasdaq only | 14.15% | 6.85% | -22.81% | 0 | -4.80 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | 50/50 | 18.95% | 9.07% | -13.15% | 0 | +0.00 |

## Assessment

- 5y at +/-3%: **6 switches**, return **+61.79%**, excess vs 50/50 **+20.00 pp**.
- 5y at +/-5%: **4 switches**, return **+66.98%**, excess vs 50/50 **+25.19 pp**.
- 2y at +/-3%: **0 switches**, return **+41.45%**, excess vs 50/50 **+13.65 pp**.
- 2y at +/-5%: **0 switches**, return **+41.45%**, excess vs 50/50 **+13.65 pp**.

Assess both thresholds and windows together, including drawdown and excess returns. Any observed advantage is specific to these raw price levels and same-close assumptions; it does not establish a robust or directly executable XST replacement. Some scenarios have no switches and simply hold XUT; earlier switches do not establish ongoing switching activity. XUT switching underperforms the XST/XQQ switching reference in every tested scenario.

XUT replaces the earlier XLP pilot. Both pairs now use CAD and retain XQQ; live holdings and alerts are unchanged. Other candidates remain deferred.

## Data coverage, liquidity and return correlations

- **XUT.TO (CAD)**: 2021-12-16 to 2026-12-16; 1255 sessions; 0 missing; 30-day average volume 611,803 shares / 23,483,563 CAD traded; 90-day averages 547,233 shares / 19,773,695 CAD. Provider-reported split events: [{"date": "2021-12-30", "ratio": 0.983}].
  iShares S&P/TSX Capped Utilities Index ETF; Canadian utilities, not consumer staples; inception 2011-04-12. [Issuer](https://www.blackrock.com/ca/investors/en/literature/fact-sheet/xut-ishares-s-p-tsx-capped-utilities-index-etf-fund-fact-sheet-en-ca.pdf).
- **XST.TO (CAD)**: 2021-12-16 to 2026-12-16; 1255 sessions; 0 missing; 30-day average volume 77,568 shares / 5,418,858 CAD traded; 90-day averages 40,834 shares / 2,784,353 CAD. Provider-reported split events: [{"date": "2021-12-30", "ratio": 0.988}, {"date": "2024-08-09", "ratio": 2.0}, {"date": "2024-12-30", "ratio": 0.967}].
  Canadian consumer staples reference. [Issuer](https://www.blackrock.com/ca/investors/en/products/239840/ishares-sptsx-capped-consumer-staples-index-etf).
- **XQQ.TO (CAD)**: 2021-12-16 to 2026-12-16; 1255 sessions; 0 missing; 30-day average volume 463,414 shares / 29,869,228 CAD traded; 90-day averages 318,864 shares / 21,993,394 CAD. Provider-reported split events: [{"date": "2021-12-30", "ratio": 0.965}, {"date": "2024-08-09", "ratio": 3.0}].
  Nasdaq-100 CAD-hedged reference. [Issuer](https://www.blackrock.com/ca/investors/en/products/239698/ishares-nasdaq-100-index-etf-cadhedged-fund).
- XUT.TO/XQQ.TO, 5y: 2021-12-16 to 2026-12-16, 1255 paired sessions; return correlation 0.2368; last-year correlation -0.0867 (252 returns).
- XUT.TO/XQQ.TO, 2y: 2024-12-16 to 2026-12-16, 503 paired sessions; return correlation 0.1418; last-year correlation -0.0867 (252 returns).
- XST.TO/XQQ.TO, 5y: 2021-12-16 to 2026-12-16, 1255 paired sessions; return correlation 0.1765; last-year correlation -0.1883 (252 returns).
- XST.TO/XQQ.TO, 2y: 2024-12-16 to 2026-12-16, 503 paired sessions; return correlation -0.0503; last-year correlation -0.1883 (252 returns).

## Reproducibility

Provider: Yahoo Finance via yfinance 1.8.0; auto_adjust=False, actions=True. Each pair uses common observed sessions, without forward filling. Both pairs use CAD with the same XQQ series and cutoff; no FX conversion is applied.
CSV files preserve provider precision; Adj Close and actions are exported for audit but do not drive returns.
Manifest: [coverage and SHA-256 hashes](../src/etf_research_manifest.json). Daily data source: Yahoo Finance, accessed through yfinance. [Provider price-adjustment explanation](https://help.yahoo.com/kb/SLN28256.html).
Method reference: [original strategy document](./XST_XQQ_Switch_Strategy_v1.0_2026-04-17.docx).
Rerun: `python -m src.etf_research`. No account values, holdings or email alerts are used.
