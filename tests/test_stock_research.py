import unittest

import pandas as pd
from streamlit.testing.v1 import AppTest

from src import stock_research
from src.stock_research import TICKERS, counterpart, load_closes, run_scenarios


def synthetic(premium_path):
    dates = pd.bdate_range("2020-01-01", periods=len(premium_path))
    return pd.DataFrame({
        "Date": dates, "Close_staples": [100 * (1 + p / 100) for p in premium_path], "Close_nasdaq": 100.0,
    })


class TestStockResearch(unittest.TestCase):
    def test_counterpart_by_market(self):
        self.assertEqual(counterpart("XDV.TO"), ("XQQ.TO", "CAD"))
        self.assertEqual(counterpart("FSTA"), ("QQQ", "USD"))

    def test_requested_tickers_configured(self):
        for ticker in ("XDV.TO", "XEI.TO", "XIC.TO", "RBNK.TO", "VDY.TO", "CDZ.TO", "FSTA"):
            self.assertIn(ticker, TICKERS)

    def test_no_switch_equals_held(self):
        summary, _, switches = run_scenarios(synthetic([0.0] * 400), "AAA.TO", "XQQ.TO")
        self.assertTrue(all(len(trades) == 0 for trades in switches.values()))
        self.assertTrue((summary["Excess vs held only (pp)"].abs() < 1e-9).all())

    def test_switch_triggers_at_threshold(self):
        path = [0.0] * 100 + [6.0] * 100 + [0.0] * 200
        summary, _, switches = run_scenarios(synthetic(path), "AAA.TO", "XQQ.TO")
        self.assertEqual(len(switches[(5, 5)]), 1)
        self.assertEqual(switches[(5, 5)]["To"].iloc[0], "XQQ.TO")
        self.assertEqual(set(summary["Strategy"]), set(stock_research.STRATEGIES))

    def test_committed_data_loads(self):
        for ticker in TICKERS:
            self.assertGreater(len(load_closes(ticker)), 500, ticker)


def page_script():
    from src.stock_pages import render_overview, render_stock_page
    render_stock_page("XDV.TO")
    render_overview()


def profile_pages_script():
    from src.stock_pages import render_stock_page
    from src.stock_research import TICKERS
    for ticker in TICKERS:
        render_stock_page(ticker)
    render_stock_page("NEW.TO")


class TestStockPages(unittest.TestCase):
    def test_pages_render_without_error(self):
        at = AppTest.from_function(page_script, default_timeout=60).run()
        self.assertEqual(len(at.exception), 0)
        self.assertEqual(at.title[0].value, "XDV.TO vs XQQ.TO")

    def test_fund_profiles_show_holdings_dates_and_sources(self):
        at = AppTest.from_function(profile_pages_script, default_timeout=60).run()
        self.assertFalse(at.exception)
        holdings = [item.value for item in at.markdown if "Largest holdings" in item.value]
        captions = [item.value for item in at.caption if "Holdings snapshot as of" in item.value]
        self.assertEqual(len(holdings), len(TICKERS))
        self.assertEqual(len(captions), len(TICKERS))
        self.assertTrue(any("Canadian Tire 9.14%" in item for item in holdings))
        self.assertTrue(any("Walmart 14.99%" in item for item in holdings))
        self.assertTrue(any("2026-10-31" in item and "/RBNK/holdings/" in item for item in captions))
        self.assertTrue(any("not available" in item.value for item in at.info))


if __name__ == "__main__":
    unittest.main()
