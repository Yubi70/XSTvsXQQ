# XUT replacement research: original-method pilot

Data cutoff: **2026-12-29**. Retrieved: 2026-12-29T22:05:43.763725+00:00.

## Method

Original method: premium = (defensive ETF Close - Nasdaq Close) / Nasdaq Close * 100; thresholds +/-3% and +/-5%; start in the defensive ETF; switch only to the opposite ETF. Defensive means XUT (utilities) in the pilot and XST (consumer staples) in the reference. Earn each day's return in the previous holding, then execute at that day's close. Initial capital 10,000 in each pair's own currency; fractional shares; unrebalanced 50/50 benchmark. No dividends, fees, slippage or taxes. Signals and executions at the same close are optimistic and not guaranteed executable.

## Critical limitations

Raw share-price differences are not valuations. Share denominations and splits can dominate signals; Yahoo Close is not dividend-adjusted but is normally split-restated, not historical as-traded prices. No rebasing or reconstruction of as-traded prices is used. Zero-switch results are retained. Both XUT/XQQ and XST/XQQ use CAD prices, without FX conversion. XUT is a utilities sector fund, not a like-for-like consumer staples replacement. Correlations use daily returns, not price levels. Historical performance cannot establish the best future investment. XUT replaces the earlier XLP pilot; selecting a new fund after seeing XLP's results introduces selection bias. IYK, KXI, FSTA and VDC remain deferred.

## Results

| Pair / currency | Years | Threshold | Strategy | Return | CAGR | Max drawdown | Switches | Excess vs 50/50 (pp) |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Switching | 62.81% | 10.24% | -28.72% | 6 | +19.13 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Defensive only | 31.18% | 5.58% | -32.21% | 0 | -12.50 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | Nasdaq only | 56.18% | 9.33% | -36.08% | 0 | +12.50 |
| XUT.TO/XQQ.TO (CAD) | 5 | 3% | 50/50 | 43.68% | 7.52% | -24.91% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Switching | 68.03% | 10.94% | -22.83% | 4 | +24.36 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Defensive only | 31.18% | 5.58% | -32.21% | 0 | -12.50 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | Nasdaq only | 56.18% | 9.33% | -36.08% | 0 | +12.50 |
| XUT.TO/XQQ.TO (CAD) | 5 | 5% | 50/50 | 43.68% | 7.52% | -24.91% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Switching | 46.27% | 20.99% | -12.73% | 0 | +10.11 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Defensive only | 46.27% | 20.99% | -12.73% | 0 | +10.11 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | Nasdaq only | 26.05% | 12.30% | -22.72% | 0 | -10.11 |
| XUT.TO/XQQ.TO (CAD) | 2 | 3% | 50/50 | 36.16% | 16.72% | -12.90% | 0 | +0.00 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Switching | 46.27% | 20.99% | -12.73% | 0 | +10.11 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Defensive only | 46.27% | 20.99% | -12.73% | 0 | +10.11 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | Nasdaq only | 26.05% | 12.30% | -22.72% | 0 | -10.11 |
| XUT.TO/XQQ.TO (CAD) | 2 | 5% | 50/50 | 36.16% | 16.72% | -12.90% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Switching | 188.22% | 23.58% | -30.65% | 13 | +119.11 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Defensive only | 82.03% | 12.73% | -10.72% | 0 | +12.92 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | Nasdaq only | 56.18% | 9.33% | -36.08% | 0 | -12.92 |
| XST.TO/XQQ.TO (CAD) | 5 | 3% | 50/50 | 69.10% | 11.08% | -18.69% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Switching | 202.57% | 24.79% | -30.65% | 9 | +133.47 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Defensive only | 82.03% | 12.73% | -10.72% | 0 | +12.92 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | Nasdaq only | 56.18% | 9.33% | -36.08% | 0 | -12.92 |
| XST.TO/XQQ.TO (CAD) | 5 | 5% | 50/50 | 69.10% | 11.08% | -18.69% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Switching | 91.84% | 38.60% | -18.04% | 11 | +63.17 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Defensive only | 31.30% | 14.62% | -10.72% | 0 | +2.63 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | Nasdaq only | 26.05% | 12.30% | -22.72% | 0 | -2.63 |
| XST.TO/XQQ.TO (CAD) | 2 | 3% | 50/50 | 28.67% | 13.46% | -11.09% | 0 | +0.00 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Switching | 69.00% | 30.07% | -15.56% | 5 | +40.32 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Defensive only | 31.30% | 14.62% | -10.72% | 0 | +2.63 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | Nasdaq only | 26.05% | 12.30% | -22.72% | 0 | -2.63 |
| XST.TO/XQQ.TO (CAD) | 2 | 5% | 50/50 | 28.67% | 13.46% | -11.09% | 0 | +0.00 |

## Assessment

- 5y at +/-3%: **6 switches**, return **+62.81%**, excess vs 50/50 **+19.13 pp**.
- 5y at +/-5%: **4 switches**, return **+68.03%**, excess vs 50/50 **+24.36 pp**.
- 2y at +/-3%: **0 switches**, return **+46.27%**, excess vs 50/50 **+10.11 pp**.
- 2y at +/-5%: **0 switches**, return **+46.27%**, excess vs 50/50 **+10.11 pp**.

Assess both thresholds and windows together, including drawdown and excess returns. Any observed advantage is specific to these raw price levels and same-close assumptions; it does not establish a robust or directly executable XST replacement. Some scenarios have no switches and simply hold XUT; earlier switches do not establish ongoing switching activity. XUT switching underperforms the XST/XQQ switching reference in every tested scenario.

XUT replaces the earlier XLP pilot. Both pairs now use CAD and retain XQQ; live holdings and alerts are unchanged. Other candidates remain deferred.

## Data coverage, liquidity and return correlations

- **XUT.TO (CAD)**: 2021-12-29 to 2026-12-29; 1255 sessions; 0 missing; 30-day average volume 598,474 shares / 23,245,542 CAD traded; 90-day averages 548,409 shares / 19,920,921 CAD. Provider-reported split events: [{"date": "2021-12-30", "ratio": 0.983}].
  iShares S&P/TSX Capped Utilities Index ETF; Canadian utilities, not consumer staples; inception 2011-04-12. [Issuer](https://www.blackrock.com/ca/investors/en/literature/fact-sheet/xut-ishares-s-p-tsx-capped-utilities-index-etf-fund-fact-sheet-en-ca.pdf).
- **XST.TO (CAD)**: 2021-12-29 to 2026-12-29; 1255 sessions; 0 missing; 30-day average volume 80,114 shares / 5,602,555 CAD traded; 90-day averages 42,779 shares / 2,925,959 CAD. Provider-reported split events: [{"date": "2021-12-30", "ratio": 0.988}, {"date": "2024-08-09", "ratio": 2.0}, {"date": "2024-12-30", "ratio": 0.967}].
  Canadian consumer staples reference. [Issuer](https://www.blackrock.com/ca/investors/en/products/239840/ishares-sptsx-capped-consumer-staples-index-etf).
- **XQQ.TO (CAD)**: 2021-12-29 to 2026-12-29; 1255 sessions; 0 missing; 30-day average volume 437,029 shares / 28,168,584 CAD traded; 90-day averages 332,390 shares / 22,854,369 CAD. Provider-reported split events: [{"date": "2021-12-30", "ratio": 0.965}, {"date": "2024-08-09", "ratio": 3.0}].
  Nasdaq-100 CAD-hedged reference. [Issuer](https://www.blackrock.com/ca/investors/en/products/239698/ishares-nasdaq-100-index-etf-cadhedged-fund).
- XUT.TO/XQQ.TO, 5y: 2021-12-29 to 2026-12-29, 1255 paired sessions; return correlation 0.2348; last-year correlation -0.0853 (252 returns).
- XUT.TO/XQQ.TO, 2y: 2024-12-30 to 2026-12-29, 502 paired sessions; return correlation 0.1223; last-year correlation -0.0853 (252 returns).
- XST.TO/XQQ.TO, 5y: 2021-12-29 to 2026-12-29, 1255 paired sessions; return correlation 0.1721; last-year correlation -0.1881 (252 returns).
- XST.TO/XQQ.TO, 2y: 2024-12-30 to 2026-12-29, 502 paired sessions; return correlation -0.0578; last-year correlation -0.1881 (252 returns).

## Reproducibility

Provider: Yahoo Finance via yfinance 1.9.0; auto_adjust=False, actions=True. Each pair uses common observed sessions, without forward filling. Both pairs use CAD with the same XQQ series and cutoff; no FX conversion is applied.
CSV files preserve provider precision; Adj Close and actions are exported for audit but do not drive returns.
Manifest: [coverage and SHA-256 hashes](../src/etf_research_manifest.json). Daily data source: Yahoo Finance, accessed through yfinance. [Provider price-adjustment explanation](https://help.yahoo.com/kb/SLN28256.html).
Method reference: [original strategy document](./XST_XQQ_Switch_Strategy_v1.0_2026-04-17.docx).
Rerun: `python -m src.etf_research`. No account values, holdings or email alerts are used.
