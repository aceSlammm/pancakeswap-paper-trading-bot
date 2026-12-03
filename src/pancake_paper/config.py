import os

DATABASE_PATH = os.getenv("PAPER_DB_PATH", "paper_trading.db")
PAPER_TRADING = os.getenv("PAPER_TRADING", "true").lower() == "true"

if not PAPER_TRADING:
    raise RuntimeError("Real trading mode is disabled. Keep PAPER_TRADING=true.")
