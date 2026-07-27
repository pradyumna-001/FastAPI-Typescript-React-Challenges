from pydantic import BaseModel, Field
from fastapi import FastAPI, HTTPException, status


app = FastAPI()


class PositionCreate(BaseModel):
    ticker: str
    asset_class: str
    quantity: float = Field(ge=0)
    avg_price: float = Field(ge=0)
    current_price: float = Field(ge=0)


class Position(PositionCreate):
    id: int


class PortfolioSummary(BaseModel):
    total_market_value: float
    total_pnl: float
    breakdown_by_asset: dict[str, float]


class PnLResponse(BaseModel):
    position_id: int
    pnl: float
    pnl_percent: float


positions: list[Position] = [
    Position(id=1, ticker="PETR4", asset_class="equity", quantity=500, avg_price=32.50, current_price=38.10),
    Position(id=2, ticker="VALE3", asset_class="equity", quantity=200, avg_price=68.00, current_price=61.20),
    Position(id=3, ticker="TESOURO-SELIC-2029", asset_class="fixed_income", quantity=10, avg_price=1000.00, current_price=1042.30),
    Position(id=4, ticker="IVVB11", asset_class="fund", quantity=80, avg_price=245.00, current_price=258.75),
    Position(id=5, ticker="PETR4", asset_class="equity", quantity=100, avg_price=40.00, current_price=38.10),
]


next_id = 6


@app.post("/positions", response_model=Position, status_code=status.HTTP_201_CREATED)
def create_position(position: PositionCreate):
    global next_id
    new_position = Position(id=next_id, **position.model_dump())
    positions.append(new_position)
    next_id += 1

    return new_position


@app.get("/positions", response_model=list[Position])
def read_all_positions():
    return positions


@app.get("/positions/{position_id}", response_model=Position)
def get_position(position_id: int):
    for position in positions:
        if position.id == position_id:
            return position

    raise HTTPException(status_code=404, detail="Position not found")


@app.delete("/positions/{position_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_position(position_id: int) -> None:
    for position in positions:
        if position.id == position_id:
            positions.remove(position)
            return 

    raise HTTPException(status_code=404, detail="Position not found")


@app.get("/positions/{position_id}/pnl", response_model=PnLResponse)
def position_pnl(position_id: int):
    for position in positions:
        if position.id == position_id:
            pnl = (position.current_price - position.avg_price) * position.quantity
            pnl_percent = ((position.current_price - position.avg_price) / position.avg_price * 100) if position.avg_price > 0 else -1
            return {
                "position_id": position_id,
                "pnl": pnl,
                "pnl_percent": pnl_percent
            }

    raise HTTPException(status_code=404, detail="Position not found")


@app.get("/portfolio/summary", response_model=PortfolioSummary)
def aggregate_view_portfolio():
    result = {
        "total_market_value": 0,
        "total_pnl": 0,
        "breakdown_by_asset": {}
    }

    for position in positions:
        result["total_market_value"] += position.current_price * position.quantity
        result["total_pnl"] += (position.current_price - position.avg_price) * position.quantity
        if position.asset_class in result["breakdown_by_asset"]:
            result["breakdown_by_asset"][position.asset_class] += position.current_price * position.quantity
        else:
            result["breakdown_by_asset"][position.asset_class] = position.current_price * position.quantity

    return result
            
