import math


class PaperBroker:
    def __init__(self, initial_balance: float, fee_bps: float = 25, slippage_bps: float = 50):
        if initial_balance <= 0:
            raise ValueError("initial_balance must be positive")
        self.initial_balance = initial_balance
        self.cash = initial_balance
        self.quantity = 0.0
        self.fee_bps = fee_bps
        self.slippage_bps = slippage_bps
        self.trades: list[dict] = []

    def buy(self, price: float, quantity: float | None = None) -> dict:
        executed_price = price * (1 + self.slippage_bps / 10_000)
        fee_multiplier = 1 + self.fee_bps / 10_000

        if quantity is None:
            # Leave a tiny rounding margin for floating-point arithmetic.
            quantity = self.cash / (executed_price * fee_multiplier) * (1 - 1e-12)

        gross = quantity * executed_price
        fee = gross * self.fee_bps / 10_000
        total = gross + fee
        if total > self.cash:
            raise ValueError("Insufficient paper balance")

        self.cash -= total
        self.quantity += quantity
        trade = {"action": "BUY", "quantity": quantity, "price": executed_price, "fee": fee, "total": gross}
        self.trades.append(trade)
        return trade

    def sell(self, price: float, quantity: float | None = None) -> dict:
        executed_price = price * (1 - self.slippage_bps / 10_000)
        quantity = self.quantity if quantity is None else quantity
        if quantity <= 0 or quantity > self.quantity:
            raise ValueError("Insufficient paper holdings")

        gross = quantity * executed_price
        fee = gross * self.fee_bps / 10_000
        net = gross - fee
        self.quantity -= quantity
        self.cash += net
        trade = {"action": "SELL", "quantity": quantity, "price": executed_price, "fee": fee, "total": gross}
        self.trades.append(trade)
        return trade

    def equity(self, price: float) -> float:
        return self.cash + self.quantity * price


def maximum_drawdown(equity_curve: list[float]) -> float:
    if not equity_curve:
        return 0.0

    peak = equity_curve[0]
    max_drawdown = 0.0
    for value in equity_curve:
        peak = max(peak, value)
        max_drawdown = max(max_drawdown, (peak - value) / peak)
    return max_drawdown * 100


def run_backtest(prices: list[float], initial_balance: float = 1000, fast_window: int = 2, slow_window: int = 4, fee_bps: float = 25, slippage_bps: float = 50) -> dict:
    if len(prices) < slow_window:
        raise ValueError("Not enough prices for the slow moving-average window")

    from .strategy import crossover_signal

    broker = PaperBroker(initial_balance, fee_bps, slippage_bps)
    signals = crossover_signal(prices, fast_window, slow_window)
    equity_curve = [initial_balance]

    for index, (price, signal) in enumerate(zip(prices, signals)):
        if signal == 1 and broker.quantity == 0:
            broker.buy(price)
        elif signal == -1 and broker.quantity > 0:
            broker.sell(price)
        equity_curve.append(broker.equity(price))

    final_equity = broker.equity(prices[-1])
    net_return = (final_equity - initial_balance) / initial_balance * 100

    return {
        "initial_balance": initial_balance,
        "final_balance": final_equity,
        "net_return_pct": net_return,
        "max_drawdown_pct": maximum_drawdown(equity_curve),
        "trades": broker.trades,
    }
