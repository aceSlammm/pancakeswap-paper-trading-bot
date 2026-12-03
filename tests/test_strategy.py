import math

from pancake_paper.paper_broker import maximum_drawdown, run_backtest
from pancake_paper.strategy import crossover_signal


def test_crossover_signal():
    signals = crossover_signal([100, 102, 104, 103, 101, 99, 98, 96, 97, 99], 2, 4)
    assert 1 in signals
    assert -1 in signals


def test_backtest_returns_finite_metrics():
    result = run_backtest([100, 102, 101, 105, 108, 107, 112, 115, 113, 118])
    assert math.isfinite(result["final_balance"])
    assert math.isfinite(result["net_return_pct"])
    assert math.isfinite(result["max_drawdown_pct"])


def test_backtest_handles_buy_sell_cycle():
    result = run_backtest([100, 102, 104, 103, 101, 99, 98, 96, 97, 99])
    assert len(result["trades"]) >= 1


def test_maximum_drawdown():
    assert maximum_drawdown([100, 90, 95]) == 10
