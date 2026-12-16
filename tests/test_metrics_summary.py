import numpy as np
import pandas as pd
import pytest

from fintel.metrics import MetricsEngine


def _engine(n):
    idx = pd.date_range("2024-01-01", periods=n)
    closes = np.linspace(100.0, 110.0, n)
    df = pd.DataFrame(
        {"Open": closes, "High": closes, "Low": closes, "Close": closes, "Volume": [1000] * n},
        index=idx,
    )
    return MetricsEngine(df)


@pytest.mark.parametrize("n", [1, 2, 5, 13])
def test_summary_on_short_history_returns_none_for_unavailable_metrics(n):
    summary = _engine(n).compute_summary()
    assert summary["latest_close"] == pytest.approx(110.0 if n > 1 else 100.0)
    assert summary["rsi_14"] is None
    assert summary["sma_20"] is None
    assert summary["ema_20"] is None
    assert summary["annualized_volatility"] is None
    if n == 1:
        assert summary["sharpe_ratio"] is None
    else:
        assert summary["sharpe_ratio"] is not None


def test_summary_with_enough_history_fills_every_metric():
    summary = _engine(60).compute_summary()
    assert summary["rsi_14"] == pytest.approx(100.0)
    assert summary["sma_20"] is not None
    assert summary["sharpe_ratio"] is not None
