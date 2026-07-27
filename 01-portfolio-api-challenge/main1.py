from pydantic import BaseModel, Field
from fastapi import FastAPI, HTTPException, status

app = FastAPI()

class PositionCreate(BaseModel):
    ticker: str
    asset_class: str
    quantity: float = Field(gt=0)
    avg_price: float = Field(gt=0)
    current_price: float = Field(gt=0)


class Position(PositionCreate):
    id: int


class PnlResponse(BaseModel):
    pnl: float
    pnl_percent: float


class PortfolioSummary(BaseModel):
    total_mark_value: float = Field(ge=0)
    total_pnl: float
    breakdown_by_asset: dict[str, float]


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
    new_pos = Position(id=next_id, **position.model_dump())
    positions.append(new_pos)
    next_id += 1
    return new_pos


@app.get("/positions", response_model=list[Position])
def read_positions():
    return positions


@app.get("/positions/{position_id}", response_model=Position)
def read_position(position_id: int):
    for position in positions:
        if position.id == position_id:
            return position

    raise HTTPException(status_code=404, detail="Position not found")


@app.delete("/positions/{position_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_position(position_id: int):
    for position in positions:
        if position.id == position_id:
            positions.remove(position)
            return 

    raise HTTPException(status_code=404, detail="Position not found")


@app.get("/positions/{position_id}/pnl", response_model=PnlResponse)
def read_pnl(position_id: int):
    res = {}
    pos = read_position(position_id)
    res["pnl"] = (pos.current_price - pos.avg_price) * pos.quantity
    res["pnl_percent"] = (pos.current_price - pos.avg_price) / pos.avg_price * 100
 
    return res


@app.get("/portfolio/summary", response_model=PortfolioSummary)
def read_porfolio_summary():
    res = {
        "total_mark_value": 0,
        "total_pnl": 0,
        "breakdown_by_asset": {}
    }
    for pos in positions:
        res["total_mark_value"] += pos.current_price * pos.quantity
        res["total_pnl"] += (pos.current_price - pos.avg_price) * pos.quantity
        if pos.asset_class in res["breakdown_by_asset"]:
            res["breakdown_by_asset"][pos.asset_class] += pos.current_price * pos.quantity
        else:
            res["breakdown_by_asset"][pos.asset_class] = pos.current_price * pos.quantity

    return res
