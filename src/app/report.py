"""Reporting utilities for saving plots."""

from __future__ import annotations

from pathlib import Path
from typing import Tuple

import matplotlib.pyplot as plt
import pandas as pd


def save_equity_curve(stats: pd.Series, output_dir: str | Path = "outputs") -> Tuple[Path, plt.Figure]:
    """Plot and persist the equity curve chart."""
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    equity_curve = stats["_equity_curve"]
    if not isinstance(equity_curve, pd.DataFrame):
        equity_curve = pd.DataFrame(equity_curve)

    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(equity_curve.index, equity_curve["Equity"], label="Equity")
    ax.set_title("Equity Curve")
    ax.set_xlabel("Time")
    ax.set_ylabel("Portfolio Value")
    ax.legend()
    fig.tight_layout()

    chart_path = output_path / "equity_curve.png"
    fig.savefig(chart_path)
    return chart_path, fig
