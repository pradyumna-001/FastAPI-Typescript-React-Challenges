from pydantic import BaseModel, Field
from fastapi import FastAPI, HTTPException, status

class Side(BaseModel):
    buy: str
    sell: str


class OrderCreate(BaseModel):
    client_id: int
    ticker: str
    side: Side
    quantity: float = Field(gt=0)
    price: float = Field(gt=0)
    status: str


class Client(BaseModel):
    id: int
    orders: list[Order]


class Order(OrderCreate):
    id: int


class OrdersSummary(BaseModel):
    total_buy_vol: int
    total_sell_vol: int
    breakdown_per_ticker: dict[list, Order]


orders: list[Order] = [
    Order(id=1, client_id=1, ticker='PETR4', side="buy", quantity=2, price=10, status="open"),
    Order(id=2, client_id=2, ticker='VALE3', side="buy", quantity=1, price=11, status="open"),
    Order(id=3, client_id=1, ticker='TESOURO-SELIC-2029', side="sell", quantity=3, price=23, status="open"),
    Order(id=4, client_id=4, ticker='IVVB11', side="buy", quantity=5, price=15, status="open"),
    Order(id=5, client_id=2, ticker='PETR4', side="sell", quantity=3, price=16, status="open"),
]


next_id = 6


app = FastAPI()


@app.post("/orders", response_model=Order, status_code=status.HTTP_201_CREATED)
def create_order(order: OrderCreate):
    global next_id
    new_order = Order(id=next_id, **order.model_dump())
    orders.append(new_order)
    next_id += 1
    return new_order


@app.get("/orders", response_model=list[Order])
def list_all_orders():
    return orders


@app.get("/orders/{order_id}", response_model=Order)
def list_order(order_id: int):
    for order in orders:
        if order.id == order_id:
            return order

    raise HTTPException(status_code=404, detail="Order not found.")


@app.delete("/orders/{order_id}", status_code=status.HTTP_204_NO_CONTENT)
def removing_order(order_id: int):
    for order in orders:
        if order.id == order_id:
            order.status = "cancelled"

    raise HTTPException(status_code=404, detail="Order not found.")


# -------------------------------


@app.get("/clients/{client_id}/exposure", response_model=int)
def client_net_exposure(client_id: int):
    buy_orders = 0
    sell_orders = 0

    try:
        for order in orders:
            if order.client_id == client_id and order.status == "open":
                if order.side == "buy":
                    buy_orders += order.quantity * order.price
                else:
                    sell_orders += order.quantity * order.price
        return buy_orders - sell_orders
    except:
        return 0



@app.get("/orders/summary", response_model=OrdersSummary)
def aggregate_across_open_orders():
    res = {
        "total_buy_vol": 0,
        "total_sell_vol": 0, 
        "breakdown_per_ticker": {}
    }

    for order in orders:
        if order.status == "open":
            if order.side == "buy":
                res["total_buy_vol"] += order.quantity * order.price
            else:
                res["total_sell_vol"] += order.quantity * order.price

            ticker = order.ticker

            if ticker not in res["breakdown_per_ticker"]:
                res["breakdown_per_ticker"][ticker] = []

            res["breakdown_per_ticker"][ticker].append(order)

    return res
