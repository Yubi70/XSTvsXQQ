"""Multipage entrypoint shared by app.py and streamlit_app.py."""

import runpy

import streamlit as st

from src.stock_pages import stock_pages


def live_monitor() -> None:
    runpy.run_module("src.dashboard", run_name="__main__")


def run() -> None:
    st.set_page_config(page_title="XST vs XQQ Monitor", layout="wide")
    st.navigation(stock_pages(live_monitor)).run()
