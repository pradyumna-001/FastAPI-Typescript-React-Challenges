"""
Challenge 03 — starter scaffold (Portfolio Positions & P&L).

Fill in the endpoints described in portfolio_positions_api.md.
Skeleton is intentionally bare — you decide validation, status codes,
and how to compute derived state from executions.

Run with:  uvicorn main:app --reload
"""

from typing import Literal

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field


app = FastAPI()


# ---------- models (extend as you go) ----------

class Client(BaseModel):
    id: int


class Ticker(BaseModel):
    symbol: str
    name: str


class PriceQuote(BaseModel):
    symbol: str
    as_of: str  # ISO-8601 date
    price: float = Field(gt=0)


class Execution(BaseModel):
    id: int
    client_id: int
    symbol: str
    side: Literal["buy", "sell"]
    quantity: int = Field(gt=0)
    price: float = Field(gt=0)
    executed_at: str


class ExecutionCreate(BaseModel):
    client_id: int
    symbol: str
    side: Literal["buy", "sell"]
    quantity: int = Field(gt=0)
    price: float = Field(gt=0)
    executed_at: str


class Position(BaseModel):
    client_id: int
    symbol: str
    quantity: int
    avg_cost: float


class PositionPnL(BaseModel):
    symbol: str
    quantity: int
    avg_cost: float
    last_price: float
    market_value: float
    unrealized_pnl: float


class PnL(BaseModel):
    client_id: int
    as_of: str
    total_market_value: float
    total_unrealized_pnl: float
    positions: list[PositionPnL]


# ---------- in-memory stores ----------

clients: list[Client] = []
tickers: list[Ticker] = []
quotes: list[PriceQuote] = []
executions: list[Execution] = []

next_client_id = 1
next_execution_id = 1


# ---------- clients ----------

@app.post("/clients", response_model=Client, status_code=status.HTTP_201_CREATED)
def create_client() -> Client:
    raise NotImplementedError


@app.get("/clients", response_model=list[Client])
def list_clients() -> list[Client]:
    return clients


# ---------- tickers ----------

@app.post("/tickers", response_model=Ticker, status_code=status.HTTP_201_CREATED)
def create_ticker(payload: Ticker) -> Ticker:
    raise NotImplementedError


# ---------- prices ----------

@app.post("/prices", response_model=PriceQuote, status_code=status.HTTP_201_CREATED)
def upsert_price(payload: PriceQuote) -> PriceQuote:
    raise NotImplementedError


# ---------- executions ----------

@app.post("/executions", response_model=Execution, status_code=status.HTTP_201_CREATED)
def create_execution(payload: ExecutionCreate) -> Execution:
    raise NotImplementedError


@app.get("/executions", response_model=list[Execution])
def list_executions(client_id: int | None = None) -> list[Execution]:
    raise NotImplementedError


# ---------- derived: positions & P&L ----------

@app.get("/clients/{client_id}/positions", response_model=list[Position])
def client_positions(client_id: int) -> list[Position]:
    raise NotImplementedError


@app.get("/clients/{client_id}/pnl", response_model=PnL)
def client_pnl(client_id: int, as_of: str) -> PnL:
    raise NotImplementedError


@app.get("/portfolios/summary", response_model=dict)
def portfolio_summary(as_of: str) -> dict:
    raise NotImplementedError
