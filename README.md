PancakeSwap Paper-Trading Bot
=============================

Python-based **paper-trading MVP** for evaluating automated cryptocurrency strategies without a wallet, private key, or real funds.

Features
--------

- Backtesting from a JSON or CSV price series
- A simple moving-average crossover strategy
- Simulated buy/sell orders with configurable fee and slippage
- SQLite persistence for trades and portfolio snapshots
- FastAPI endpoints for running backtests and paper trades
- Unit tests for the strategy and broker

Safety
------

This project does **not** connect to a wallet and does not submit blockchain transactions. `PAPER_TRADING=true` is the only supported mode.

Quick start
-----------

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e "."
uvicorn pancake_paper.main:app --reload
```

Open <http://127.0.0.1:8000/docs>.

Example backtest
---------------

POST `/backtests/run`:

```json
{
  "prices": [100, 102, 101, 105, 108, 107, 112, 115, 113, 118],
  "initial_balance": 1000,
  "fast_window": 2,
  "slow_window": 4,
  "fee_bps": 25,
  "slippage_bps": 50
}
```

Run tests:

```bash
pytest
```

Roadmap
-------

1. Historical data collection
2. More strategies and risk controls
3. Live paper trading
4. Streamlit dashboard
5. Optional Next.js dashboard
