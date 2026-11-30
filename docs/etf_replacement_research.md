# XUT replacement research: original-method pilot

Data cutoff: **2026-11-30**. Retrieved: 2026-11-30T22:08:03.078295+00:00.

## Method

Original method: premium = (defensive ETF Close - Nasdaq Close) / Nasdaq Close * 100; thresholds +/-3% and +/-5%; start in the defensive ETF; switch only to the opposite ETF. Defensive means XUT (utilities) in the pilot and XST (consumer staples) in the reference. Earn each day's return in the previous holding, then execute at that day's close. Initial capital 10,000 in each pair's own currency; fractional shares; unrebalanced 50/50 benchmark. No dividends, fees, slippage or taxes. Signals and executions at the same close are optimistic and not guaranteed executable.

## Critical limitations

Raw share-price differences are not valuations. Share denominations and splits can dominate signals; Yahoo Close is not dividend-adjusted but is normally split-restated, not historical as-traded prices. No rebasing or reconstruction of as-traded prices is used. Zero-switch results are retained. Both XUT/XQQ and XST/XQQ use CAD prices, without FX conversion. XUT is a utilities sector fund, not a like-for-like consumer staples replacement. Correlations use daily returns, not price levels. Historical performance cannot establish the best future investment. XUT replaces the earlier XLP pilot; selecting a new fund after seeing XLP's results introduces selection bias. IYK, KXI, FSTA and VDC remain deferred.

## Results

| Pair / currency | Years | Threshold | Strategy | Return | CAGR | Max drawdown | Switches | Excess vs 50/50 (pp) |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Switching | 62.31% | 10.17% | -28.72% | 6 | +19.21 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Defensive only | 30.78% | 5.51% | -32.21% | 0 | -12.33 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Nasdaq only | 55.44% | 9.22% | -36.08% | 0 | +12.33 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | 50/50 | 43.11% | 7.43% | -24.73% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Switching | 67.52% | 10.87% | -22.83% | 4 | +24.42 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Defensive only | 30.78% | 5.51% | -32.21% | 0 | -12.33 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Nasdaq only | 55.44% | 9.22% | -36.08% | 0 | +12.33 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | 50/50 | 43.11% | 7.43% | -24.73% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Switching | 33.53% | 15.61% | -12.73% | 0 | +5.22 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Defensive only | 33.53% | 15.61% | -12.73% | 0 | +5.22 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Nasdaq only | 23.08% | 10.98% | -22.81% | 0 | -5.22 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | 50/50 | 28.31% | 13.32% | -13.92% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Switching | 33.53% | 15.61% | -12.73% | 0 | +5.22 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Defensive only | 33.53% | 15.61% | -12.73% | 0 | +5.22 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Nasdaq only | 23.08% | 10.98% | -22.81% | 0 | -5.22 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | 50/50 | 28.31% | 13.32% | -13.92% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Switching | 205.29% | 25.01% | -30.65% | 13 | +130.74 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Defensive only | 93.66% | 14.13% | -10.72% | 0 | +19.11 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Nasdaq only | 55.44% | 9.22% | -36.08% | 0 | -19.11 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | 50/50 | 74.55% | 11.79% | -18.17% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Switching | 220.49% | 26.23% | -30.65% | 9 | +145.94 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Defensive only | 93.66% | 14.13% | -10.72% | 0 | +19.11 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Nasdaq only | 55.44% | 9.22% | -36.08% | 0 | -19.11 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | 50/50 | 74.55% | 11.79% | -18.17% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Switching | 84.92% | 36.13% | -18.04% | 11 | +60.16 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Defensive only | 26.44% | 12.49% | -10.72% | 0 | +1.68 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Nasdaq only | 23.08% | 10.98% | -22.81% | 0 | -1.68 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | 50/50 | 24.76% | 11.74% | -13.30% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Switching | 62.02% | 27.39% | -16.99% | 5 | +37.26 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Defensive only | 26.44% | 12.49% | -10.72% | 0 | +1.68 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Nasdaq only | 23.08% | 10.98% | -22.81% | 0 | -1.68 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | 50/50 | 24.76% | 11.74% | -13.30% | 0 | +0.00 |

## Assessment

- 5y at +/-3%: **6 switches**, return **+62.31%**, excess vs 50/50 **+19.21 pp**.
- 5y at +/-5%: **4 switches**, return **+67.52%**, excess vs 50/50 **+24.42 pp**.
- 2y at +/-3%: **0 switches**, return **+33.53%**, excess vs 50/50 **+5.22 pp**.
- 2y at +/-5%: **0 switches**, return **+33.53%**, excess vs 50/50 **+5.22 pp**.

Assess both thresholds and windows together, including drawdown and excess returns. Any observed advantage is specific to these raw price levels and same-close assumptions; it does not establish a robust or directly executable XST replacement. Some scenarios have no switches and simply hold XUT; earlier switches do not establish ongoing switching activity. XUT switching underperforms the XST/XQQ switching reference in every tested scenario.

XUT replaces the earlier XLP pilot. Both pairs now use CAD and retain XQQ; live holdings and alerts are unchanged. Other candidates remain deferred.

## Data coverage, liquidity and return correlations

- **XUT.TO (CAD)**: 2021-11-30 to 2026-11-30; 1255 sessions; 0 missing; 30-day average volume 631,754 shares / 23,242,286 CAD traded; 90-day averages 518,375 shares / 18,481,819 CAD. Provider-reported split events: [{"date": "2021-12-30", "ratio": 0.983}].
  iShares S&P/TSX Capped Utilities Index ETF; Canadian utilities, not consumer staples; inception 2011-04-12. [Issuer](https://www.blackrock.com/ca/investors/en/literature/fact-sheet/xut-ishares-s-p-tsx-capped-utilities-index-etf-fund-fact-sheet-en-ca.pdf).
- **XST.TO (CAD)**: 2021-11-30 to 2026-11-30; 1255 sessions; 0 missing; 30-day average volume 56,111 shares / 3,900,393 CAD traded; 90-day averages 33,075 shares / 2,235,960 CAD. Provider-reported split events: [{"date": "2021-12-30", "ratio": 0.988}, {"date": "2024-08-09", "ratio": 2.0}, {"date": "2024-12-30", "ratio": 0.967}].
  Canadian consumer staples reference. [Issuer](https://www.blackrock.com/ca/investors/en/products/239840/ishares-sptsx-capped-consumer-staples-index-etf).
- **XQQ.TO (CAD)**: 2021-11-30 to 2026-11-30; 1255 sessions; 0 missing; 30-day average volume 400,578 shares / 26,316,647 CAD traded; 90-day averages 295,479 shares / 20,622,991 CAD. Provider-reported split events: [{"date": "2021-12-30", "ratio": 0.965}, {"date": "2024-08-09", "ratio": 3.0}].
  Nasdaq-100 CAD-hedged reference. [Issuer](https://www.blackrock.com/ca/investors/en/products/239698/ishares-nasdaq-100-index-etf-cadhedged-fund).
- XUT.TO/XQQ.TO, 5y: 2021-11-30 to 2026-11-30, 1255 paired sessions; return correlation 0.2433; last-year correlation -0.0717 (251 returns).
- XUT.TO/XQQ.TO, 2y: 2024-12-02 to 2026-11-30, 501 paired sessions; return correlation 0.1546; last-year correlation -0.0717 (251 returns).
- XST.TO/XQQ.TO, 5y: 2021-11-30 to 2026-11-30, 1255 paired sessions; return correlation 0.1787; last-year correlation -0.1853 (251 returns).
- XST.TO/XQQ.TO, 2y: 2024-12-02 to 2026-11-30, 501 paired sessions; return correlation -0.0460; last-year correlation -0.1853 (251 returns).

## Reproducibility

Provider: Yahoo Finance via yfinance 1.8.0; auto_adjust=False, actions=True. Each pair uses common observed sessions, without forward filling. Both pairs use CAD with the same XQQ series and cutoff; no FX conversion is applied.
CSV files preserve provider precision; Adj Close and actions are exported for audit but do not drive returns.
Manifest: [coverage and SHA-256 hashes](../src/etf_research_manifest.json). Daily data source: Yahoo Finance, accessed through yfinance. [Provider price-adjustment explanation](https://help.yahoo.com/kb/SLN28256.html).
Method reference: [original strategy document](./XST_XQQ_Switch_Strategy_v1.0_2026-04-17.docx).
Rerun: `python -m src.etf_research`. No account values, holdings or email alerts are used.
