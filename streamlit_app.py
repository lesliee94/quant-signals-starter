"""Streamlit UI to interact with the Quant Signals Starter."""

from __future__ import annotations

from pathlib import Path
import sys

import streamlit as st

BASE_DIR = Path(__file__).parent
SRC_PATH = BASE_DIR / "src"
if str(SRC_PATH) not in sys.path:
    sys.path.append(str(SRC_PATH))

from app.backtester import run_backtest
from app.strategy import StrategyParams

st.set_page_config(page_title="Quant Signals Starter", layout="wide")
st.title("Quant Signals Starter")
st.caption("SMA crossover with RSI filter on sample OHLCV data")

with st.sidebar:
    st.header("Parameters")
    short_window = st.number_input("Short SMA Window", min_value=5, max_value=100, value=20, step=1)
    long_window = st.number_input("Long SMA Window", min_value=10, max_value=200, value=50, step=1)
    rsi_period = st.number_input("RSI Period", min_value=5, max_value=50, value=14, step=1)
    rsi_threshold = st.slider("RSI Threshold", min_value=50, max_value=90, value=70, step=1)

    if short_window >= long_window:
        st.error("Short window must be smaller than long window")

params = StrategyParams(
    short_window=int(short_window),
    long_window=int(long_window),
    rsi_period=int(rsi_period),
    rsi_threshold=float(rsi_threshold),
)

if short_window < long_window:
    results = run_backtest(params=params)

    st.subheader("Performance Metrics")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Return %", f"{results['returns_pct']:.2f}")
    col2.metric("Max Drawdown %", f"{results['max_drawdown_pct']:.2f}")
    col3.metric("Sharpe Ratio", f"{results['sharpe_ratio']:.2f}")
    col4.metric("Trades", results["trade_count"])

    st.subheader("Equity Curve")
    st.image(results["chart_path"], caption="Equity curve saved to outputs/")

    st.info("Charts are saved to the outputs/ directory for further analysis.")
