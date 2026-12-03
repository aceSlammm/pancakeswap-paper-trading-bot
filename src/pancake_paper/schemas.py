from pydantic import BaseModel, Field


class BacktestRequest(BaseModel):
    prices: list[float] = Field(..., min_length=5)
    initial_balance: float = Field(1000, gt=0)
    fast_window: int = Field(2, ge=2)
    slow_window: int = Field(4, ge=3)
    fee_bps: float = Field(25, ge=0)
    slippage_bps: float = Field(50, ge=0)


class PaperTradeRequest(BaseModel):
    symbol: str = "CAKE/USDT"
    action: str
    quantity: float = Field(..., gt=0)
    price: float = Field(..., gt=0)
