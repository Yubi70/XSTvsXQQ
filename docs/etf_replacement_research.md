# XUT replacement research: original-method pilot

Data cutoff: **2026-12-30**. Retrieved: 2026-12-30T22:05:58.941601+00:00.

## Method

Original method: premium = (defensive ETF Close - Nasdaq Close) / Nasdaq Close * 100; thresholds +/-3% and +/-5%; start in the defensive ETF; switch only to the opposite ETF. Defensive means XUT (utilities) in the pilot and XST (consumer staples) in the reference. Earn each day's return in the previous holding, then execute at that day's close. Initial capital 10,000 in each pair's own currency; fractional shares; unrebalanced 50/50 benchmark. No dividends, fees, slippage or taxes. Signals and executions at the same close are optimistic and not guaranteed executable.

## Critical limitations

Raw share-price differences are not valuations. Share denominations and splits can dominate signals; Yahoo Close is not dividend-adjusted but is normally split-restated, not historical as-traded prices. No rebasing or reconstruction of as-traded prices is used. Zero-switch results are retained. Both XUT/XQQ and XST/XQQ use CAD prices, without FX conversion. XUT is a utilities sector fund, not a like-for-like consumer staples replacement. Correlations use daily returns, not price levels. Historical performance cannot establish the best future investment. XUT replaces the earlier XLP pilot; selecting a new fund after seeing XLP's results introduces selection bias. IYK, KXI, FSTA and VDC remain deferred.

## Results

| Pair / currency | Years | Threshold | Strategy | Return | CAGR | Max drawdown | Switches | Excess vs 50/50 (pp) |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Switching | 62.16% | 10.15% | -28.72% | 6 | +19.24 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Defensive only | 30.65% | 5.49% | -32.21% | 0 | -12.26 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Nasdaq only | 55.18% | 9.19% | -35.80% | 0 | +12.26 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | 50/50 | 42.91% | 7.40% | -24.75% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Switching | 67.36% | 10.85% | -22.83% | 4 | +24.45 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Defensive only | 30.65% | 5.49% | -32.21% | 0 | -12.26 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Nasdaq only | 55.18% | 9.19% | -35.80% | 0 | +12.26 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | 50/50 | 42.91% | 7.40% | -24.75% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Switching | 45.59% | 20.68% | -12.73% | 0 | +10.45 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Defensive only | 45.59% | 20.68% | -12.73% | 0 | +10.45 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Nasdaq only | 24.69% | 11.68% | -22.72% | 0 | -10.45 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | 50/50 | 35.14% | 16.26% | -12.90% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Switching | 45.59% | 20.68% | -12.73% | 0 | +10.45 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Defensive only | 45.59% | 20.68% | -12.73% | 0 | +10.45 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Nasdaq only | 24.69% | 11.68% | -22.72% | 0 | -10.45 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | 50/50 | 35.14% | 16.26% | -12.90% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Switching | 184.94% | 23.30% | -30.65% | 13 | +116.67 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Defensive only | 81.37% | 12.65% | -10.72% | 0 | +13.10 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Nasdaq only | 55.18% | 9.19% | -35.80% | 0 | -13.10 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | 50/50 | 68.28% | 10.97% | -18.58% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Switching | 199.13% | 24.50% | -30.65% | 9 | +130.86 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Defensive only | 81.37% | 12.65% | -10.72% | 0 | +13.10 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Nasdaq only | 55.18% | 9.19% | -35.80% | 0 | -13.10 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | 50/50 | 68.28% | 10.97% | -18.58% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Switching | 89.78% | 37.79% | -18.04% | 11 | +61.98 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Defensive only | 30.91% | 14.43% | -10.72% | 0 | +3.11 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Nasdaq only | 24.69% | 11.68% | -22.72% | 0 | -3.11 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | 50/50 | 27.80% | 13.06% | -11.09% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Switching | 67.18% | 29.32% | -15.56% | 5 | +39.38 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Defensive only | 30.91% | 14.43% | -10.72% | 0 | +3.11 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Nasdaq only | 24.69% | 11.68% | -22.72% | 0 | -3.11 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | 50/50 | 27.80% | 13.06% | -11.09% | 0 | +0.00 |

## Assessment

- 5y at +/-3%: **6 switches**, return **+62.16%**, excess vs 50/50 **+19.24 pp**.
- 5y at +/-5%: **4 switches**, return **+67.36%**, excess vs 50/50 **+24.45 pp**.
- 2y at +/-3%: **0 switches**, return **+45.59%**, excess vs 50/50 **+10.45 pp**.
- 2y at +/-5%: **0 switches**, return **+45.59%**, excess vs 50/50 **+10.45 pp**.

Assess both thresholds and windows together, including drawdown and excess returns. Any observed advantage is specific to these raw price levels and same-close assumptions; it does not establish a robust or directly executable XST replacement. Some scenarios have no switches and simply hold XUT; earlier switches do not establish ongoing switching activity. XUT switching underperforms the XST/XQQ switching reference in every tested scenario.

XUT replaces the earlier XLP pilot. Both pairs now use CAD and retain XQQ; live holdings and alerts are unchanged. Other candidates remain deferred.

## Data coverage, liquidity and return correlations

- **XUT.TO (CAD)**: 2021-12-30 to 2026-12-30; 1255 sessions; 0 missing; 30-day average volume 585,312 shares / 22,763,295 CAD traded; 90-day averages 539,345 shares / 19,602,106 CAD. Provider-reported split events: [{"date": "2021-12-30", "ratio": 0.983}].
  iShares S&P/TSX Capped Utilities Index ETF; Canadian utilities, not consumer staples; inception 2011-04-12. [Issuer](https://www.blackrock.com/ca/investors/en/literature/fact-sheet/xut-ishares-s-p-tsx-capped-utilities-index-etf-fund-fact-sheet-en-ca.pdf).
- **XST.TO (CAD)**: 2021-12-30 to 2026-12-30; 1255 sessions; 0 missing; 30-day average volume 79,949 shares / 5,591,131 CAD traded; 90-day averages 42,654 shares / 2,920,176 CAD. Provider-reported split events: [{"date": "2021-12-30", "ratio": 0.988}, {"date": "2024-08-09", "ratio": 2.0}, {"date": "2024-12-30", "ratio": 0.967}].
  Canadian consumer staples reference. [Issuer](https://www.blackrock.com/ca/investors/en/products/239840/ishares-sptsx-capped-consumer-staples-index-etf).
- **XQQ.TO (CAD)**: 2021-12-30 to 2026-12-30; 1255 sessions; 0 missing; 30-day average volume 433,224 shares / 27,921,246 CAD traded; 90-day averages 333,485 shares / 22,921,614 CAD. Provider-reported split events: [{"date": "2021-12-30", "ratio": 0.965}, {"date": "2024-08-09", "ratio": 3.0}].
  Nasdaq-100 CAD-hedged reference. [Issuer](https://www.blackrock.com/ca/investors/en/products/239698/ishares-nasdaq-100-index-etf-cadhedged-fund).
- XUT.TO/XQQ.TO, 5y: 2021-12-30 to 2026-12-30, 1255 paired sessions; return correlation 0.2351; last-year correlation -0.0828 (252 returns).
- XUT.TO/XQQ.TO, 2y: 2024-12-30 to 2026-12-30, 503 paired sessions; return correlation 0.1233; last-year correlation -0.0828 (252 returns).
- XST.TO/XQQ.TO, 5y: 2021-12-30 to 2026-12-30, 1255 paired sessions; return correlation 0.1723; last-year correlation -0.1865 (252 returns).
- XST.TO/XQQ.TO, 2y: 2024-12-30 to 2026-12-30, 503 paired sessions; return correlation -0.0572; last-year correlation -0.1865 (252 returns).

## Reproducibility

Provider: Yahoo Finance via yfinance 1.9.0; auto_adjust=False, actions=True. Each pair uses common observed sessions, without forward filling. Both pairs use CAD with the same XQQ series and cutoff; no FX conversion is applied.
CSV files preserve provider precision; Adj Close and actions are exported for audit but do not drive returns.
Manifest: [coverage and SHA-256 hashes](../src/etf_research_manifest.json). Daily data source: Yahoo Finance, accessed through yfinance. [Provider price-adjustment explanation](https://help.yahoo.com/kb/SLN28256.html).
Method reference: [original strategy document](./XST_XQQ_Switch_Strategy_v1.0_2026-04-17.docx).
Rerun: `python -m src.etf_research`. No account values, holdings or email alerts are used.
