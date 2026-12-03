import pytest

from pancake_paper.paper_broker import PaperBroker


def test_buy_and_sell_updates_balance_and_quantity():
    broker = PaperBroker(initial_balance=1000)
    broker.buy(100)
    assert broker.quantity > 0

    broker.sell(110)
    assert broker.quantity == 0
    assert broker.equity(110) > 0


def test_buy_rejects_insufficient_balance():
    broker = PaperBroker(initial_balance=10)
    with pytest.raises(ValueError):
        broker.buy(100, quantity=1)
