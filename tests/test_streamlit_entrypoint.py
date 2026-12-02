import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

import streamlit as st
from streamlit.testing.v1 import AppTest


class TestStreamlitEntrypoint(unittest.TestCase):
    def test_all_entrypoints_register_stock_navigation(self):
        root = Path(__file__).resolve().parents[1]
        for entrypoint in ("app.py", "streamlit_app.py", "src/dashboard.py"):
            with self.subTest(entrypoint=entrypoint):
                selected_page = MagicMock()
                with patch.object(st, "navigation", return_value=selected_page) as navigation:
                    app = AppTest.from_file(str(root / entrypoint)).run(timeout=30)
                self.assertFalse(app.exception)
                navigation.assert_called_once()
                pages = navigation.call_args.args[0]
                self.assertEqual([page.title for page in pages][:3], [
                    "Live Monitor", "All stocks", "XST.TO",
                ])
                selected_page.run.assert_called_once()

    def test_cloud_workflow_persists_prices_and_position_state(self):
        root = Path(__file__).resolve().parents[1]
        workflow = (root / ".github/workflows/monitor.yml").read_text(encoding="utf-8")
        self.assertIn("git add -- src/monitor_log.csv", workflow)
        self.assertIn("git add -f -- src/position_state.json", workflow)
        self.assertIn("git diff --cached --quiet", workflow)
        self.assertIn("python -m src.monitor --once", workflow)

    def test_devcontainer_does_not_launch_local_dashboard(self):
        root = Path(__file__).resolve().parents[1]
        config = (root / ".devcontainer/devcontainer.json").read_text(encoding="utf-8")
        self.assertNotIn("postAttachCommand", config)
        self.assertNotIn("openPreview", config)

    def test_streamlit_cloud_entrypoints_exist(self):
        root = Path(__file__).resolve().parents[1]
        self.assertTrue((root / "app.py").exists(), "Expected Streamlit Cloud entrypoint app.py")
        self.assertTrue((root / "streamlit_app.py").exists(), "Expected Streamlit entrypoint streamlit_app.py")


if __name__ == "__main__":
    unittest.main()
