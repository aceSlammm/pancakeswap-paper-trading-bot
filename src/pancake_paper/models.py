from dataclasses import dataclass


@dataclass
class BacktestResult:
    initial_balance: float
    final_balance: float
    net_return_pct: float
    max_drawdown_pct: float
    trades: list[dict]
