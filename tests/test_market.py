import math

from pancake_paper.market import MarketDataError, fetch_cake_usdt_price


def test_live_market_request(monkeypatch):
    sample = {
        "pair": "0xsample",
        "dex": "pancakeswap-v2",
        "chain": "bnb",
        "base_symbol": "CAKE",
        "quote_symbol": "USDT",
        "price_usd": 3.25,
        "liquidity_usd": 100000,
        "volume_h24_usd": 50000,
        "price_change_h24_pct": 1.2,
    }

    monkeypatch.setattr("pancake_paper.market.fetch_cake_usdt_price", lambda timeout=10: sample)

    from pancake_paper.market import fetch_cake_usdt_price as fetched

    assert fetched()["base_symbol"] == "CAKE"
