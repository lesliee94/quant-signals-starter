"""Trading strategy primitives."""

from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Dict, Any

import numpy as np
import pandas as pd
from backtesting import Strategy
from backtesting.lib import crossover


@dataclass
class StrategyParams:
    """Parameter bundle for the SMA + RSI strategy."""

    short_window: int = 20
    long_window: int = 50
    rsi_period: int = 14
    rsi_threshold: float = 70.0

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def sma(series: pd.Series | np.ndarray, window: int) -> pd.Series:
    return pd.Series(series).rolling(window).mean()


def rsi(series: pd.Series | np.ndarray, period: int) -> pd.Series:
    delta = pd.Series(series).diff()
    up = delta.clip(lower=0)
    down = -delta.clip(upper=0)
    gain = up.ewm(alpha=1 / period, adjust=False).mean()
    loss = down.ewm(alpha=1 / period, adjust=False).mean()
    rs = gain / loss
    rsi_values = 100 - (100 / (1 + rs))
    return rsi_values.fillna(50)


class SMACrossRSIStrategy(Strategy):
    """Simple SMA crossover strategy with RSI filtering."""

    short_window = 20
    long_window = 50
    rsi_period = 14
    rsi_threshold = 70.0

    def init(self) -> None:  # type: ignore[override]
        self.short_sma = self.I(sma, self.data.Close, int(self.short_window))
        self.long_sma = self.I(sma, self.data.Close, int(self.long_window))
        self.rsi = self.I(rsi, self.data.Close, int(self.rsi_period))

    def next(self) -> None:  # type: ignore[override]
        if crossover(self.short_sma, self.long_sma) and self.rsi[-1] < self.rsi_threshold:
            if not self.position.is_long:
                self.position.close()
                self.buy()
        elif crossover(self.long_sma, self.short_sma) and self.rsi[-1] > 100 - self.rsi_threshold:
            if not self.position.is_short:
                self.position.close()
                self.sell()
