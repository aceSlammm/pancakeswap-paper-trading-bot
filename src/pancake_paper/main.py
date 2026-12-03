from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException

from .config import DATABASE_PATH
from .db import connect
from .paper_broker import run_backtest
from .schemas import BacktestRequest, PaperTradeRequest


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.db = connect(DATABASE_PATH)
    yield
    app.state.db.close()


app = FastAPI(title="PancakeSwap Paper-Trading Bot", lifespan=lifespan)


@app.get("/health")
def health():
    return {"status": "ok", "mode": "paper-trading"}


@app.post("/backtests/run")
def backtest(request: BacktestRequest):
    if request.fast_window >= request.slow_window:
        raise HTTPException(status_code=422, detail="fast_window must be smaller than slow_window")

    try:
        return run_backtest(
            request.prices,
            request.initial_balance,
            request.fast_window,
            request.slow_window,
            request.fee_bps,
            request.slippage_bps,
        )
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error


@app.post("/paper/trades")
def create_paper_trade(request: PaperTradeRequest):
    if request.action.upper() not in {"BUY", "SELL"}:
        raise HTTPException(status_code=422, detail="action must be BUY or SELL")

    fee_rate = 25 / 10_000
    gross = request.quantity * request.price
    fee = gross * fee_rate

    app.state.db.execute(
        "INSERT INTO paper_trades (symbol, action, quantity, price, fee, total) VALUES (?, ?, ?, ?, ?, ?)",
        (request.symbol, request.action.upper(), request.quantity, request.price, fee, gross),
    )
    app.state.db.commit()
    return {"status": "recorded", "symbol": request.symbol, "action": request.action.upper(), "fee": fee}


@app.get("/paper/trades")
def list_paper_trades():
    rows = app.state.db.execute("SELECT * FROM paper_trades ORDER BY id DESC LIMIT 100").fetchall()
    return [dict(row) for row in rows]
