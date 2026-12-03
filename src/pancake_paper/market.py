from __future__ import annotations

import json
from urllib.parse import quote
from urllib.request import urlopen


DEXSCREENER_SEARCH_URL = "https://api.dexscreener.com/latest/dex/search?q={query}"


class MarketDataError(RuntimeError):
    pass


def fetch_cake_usdt_price(timeout: float = 10.0) -> dict:
    """Fetch the latest PancakeSwap CAKE/USDT pair price from DexScreener.

    This function is read-only. It does not create wallets or send transactions.
    """
    url = DEXSCREENER_SEARCH_URL.format(query=quote("CAKE/USDT"))

    try:
        with urlopen(url, timeout=timeout) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except Exception as error:
        raise MarketDataError("Could not fetch CAKE/USDT market data") from error

    candidates = payload.get("pairs") or []
    for pair in candidates:
        chain = pair.get("chainId")
        dex = str(pair.get("dexId", "")).lower()
        base = (pair.get("baseToken") or {}).get("symbol", "").upper()
        quote_symbol = (pair.get("quoteToken") or {}).get("symbol", "").upper()

        if chain == "bnb" and dex in {"pancakeswap", "pancakeswap-v2", "pancakeswap-v3"}:
            if base == "CAKE" and quote_symbol == "USDT":
                price = pair.get("priceUsd")
                if price is not None:
                    return {
                        "pair": pair.get("pairAddress"),
                        "dex": pair.get("dexId"),
                        "chain": chain,
                        "base_symbol": base,
                        "quote_symbol": quote_symbol,
                        "price_usd": float(price),
                        "liquidity_usd": (pair.get("liquidity") or {}).get("usd"),
                        "volume_h24_usd": (pair.get("volume") or {}).get("h24"),
                        "price_change_h24_pct": (pair.get("priceChange") or {}).get("h24"),
                    }

    raise MarketDataError("No BNB PancakeSwap CAKE/USDT pair was found")
