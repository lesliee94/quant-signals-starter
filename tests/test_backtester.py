from pathlib import Path

from app.backtester import run_backtest


def test_backtest_outputs_required_fields(tmp_path):
    data_path = Path("data/sample.csv")
    results = run_backtest(data_path=data_path)

    for key in {"returns_pct", "max_drawdown_pct", "sharpe_ratio", "trade_count", "chart_path"}:
        assert key in results

    assert Path(results["chart_path"]).exists()
    assert isinstance(results["trade_count"], int)
