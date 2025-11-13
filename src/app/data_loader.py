"""Utility helpers for ingesting local CSV data."""

from __future__ import annotations

from pathlib import Path

import pandas as pd


def load_price_data(csv_path: str | Path) -> pd.DataFrame:
    """Load OHLCV data from ``csv_path`` and normalize date column."""
    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(f"Data file not found: {csv_path}")

    data = pd.read_csv(path)
    if "Date" in data.columns:
        data["Date"] = pd.to_datetime(data["Date"])
        data.set_index("Date", inplace=True)

    expected_cols = {"Open", "High", "Low", "Close", "Volume"}
    missing = expected_cols - set(data.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    return data
