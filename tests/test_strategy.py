from pathlib import Path

import numpy as np
import pandas as pd

from app.backtester import run_backtest
from app.strategy import StrategyParams


def _build_trending_csv(path: Path) -> None:
    periods = 200
    prices = np.linspace(100, 120, periods)
    df = pd.DataFrame(
        {
            "Date": pd.date_range("2023-01-01", periods=periods, freq="D"),
            "Open": prices,
            "High": prices + 0.5,
            "Low": prices - 0.5,
            "Close": prices,
            "Volume": np.full(periods, 500),
        }
    )
    df.to_csv(path, index=False)


def test_rsi_filter_controls_trades(tmp_path):
    data_file = tmp_path / "trend.csv"
    _build_trending_csv(data_file)

    relaxed = run_backtest(
        data_path=data_file,
        params=StrategyParams(short_window=5, long_window=20, rsi_threshold=90),
    )
    strict = run_backtest(
        data_path=data_file,
        params=StrategyParams(short_window=5, long_window=20, rsi_threshold=30),
    )

    assert relaxed["trade_count"] >= strict["trade_count"]
