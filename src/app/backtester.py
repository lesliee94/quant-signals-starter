"""Backtesting helpers that glue together strategy and reporting."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Dict, Any, Sequence

from backtesting import Backtest
import matplotlib.pyplot as plt

from .data_loader import load_price_data
from .report import save_equity_curve
from .strategy import SMACrossRSIStrategy, StrategyParams


DEFAULT_DATA_PATH = Path("data/sample.csv")


def run_backtest(
    data_path: str | Path = DEFAULT_DATA_PATH,
    params: StrategyParams | None = None,
) -> Dict[str, Any]:
    """Execute the SMA + RSI strategy and compute summary metrics."""
    params = params or StrategyParams()
    data = load_price_data(data_path)

    bt = Backtest(data, SMACrossRSIStrategy, cash=10000, commission=0.001, trade_on_close=True)
    stats = bt.run(**params.to_dict())

    chart_path, fig = save_equity_curve(stats)
    plt.close(fig)

    return {
        "returns_pct": float(stats["Return [%]"]),
        "max_drawdown_pct": float(stats["Max. Drawdown [%]"]),
        "sharpe_ratio": float(stats.get("Sharpe Ratio", 0.0)),
        "trade_count": int(stats["# Trades"]),
        "chart_path": str(chart_path),
    }


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run SMA + RSI sample backtest.")
    parser.add_argument("--csv", default=str(DEFAULT_DATA_PATH), help="Path to OHLCV CSV data file.")
    parser.add_argument("--short", "--short-window", dest="short_window", type=int, default=20)
    parser.add_argument("--long", "--long-window", dest="long_window", type=int, default=50)
    parser.add_argument("--rsi-period", dest="rsi_period", type=int, default=14)
    parser.add_argument(
        "--rsi-threshold",
        "--rsi",
        dest="rsi_threshold",
        type=float,
        default=70.0,
        help="RSI threshold for long entries (inverse used for exits).",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> Dict[str, Any]:
    args = parse_args(argv)
    params = StrategyParams(
        short_window=args.short_window,
        long_window=args.long_window,
        rsi_period=args.rsi_period,
        rsi_threshold=args.rsi_threshold,
    )
    summary = run_backtest(data_path=args.csv, params=params)
    for key, value in summary.items():
        print(f"{key}: {value}")
    return summary


if __name__ == "__main__":
    main()
