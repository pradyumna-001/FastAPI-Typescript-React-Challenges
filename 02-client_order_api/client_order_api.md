## Challenge: Client Order API

**Scenario:** Build an API for a brokerage desk that tracks client buy/sell orders for stocks and reports on trading activity.

### Data model

```
Order:
- id: int
- client_id: int
- ticker: str          # e.g. "PETR4"
- side: str             # "buy" or "sell"
- quantity: float
- price: float           # execution price per unit
- status: str            # "open" or "cancelled"
```

### Part 1 — Core CRUD (~15 min)
- `POST /orders` — create an order. Validate `quantity > 0`, `price > 0`, and that `side` is one of `"buy"`/`"sell"` — think about whether you want to enforce this with `Field`, a `Literal` type, or manual validation.
- `GET /orders` — list all orders.
- `GET /orders/{id}` — get one, 404 if missing.
- `DELETE /orders/{id}` — but instead of removing it from the list, set its `status` to `"cancelled"` (a soft delete — common in trading systems since orders are usually never truly erased, just voided).

### Part 2 — Business logic (~15 min)
- `GET /clients/{client_id}/exposure` — for a given client, return their **net exposure**:
  - `net_exposure = sum(quantity * price for buy orders) - sum(quantity * price for sell orders)`
  - Only count orders with `status == "open"` — cancelled orders shouldn't count.
- `GET /orders/summary` — an aggregate across all open orders:
  - total buy volume (sum of `quantity * price` for all open buy orders)
  - total sell volume (same, for sell orders)
  - a breakdown of open order count, grouped by `ticker`

### Part 3 — Edge cases (~7 min)
- A client with no orders — `/clients/{client_id}/exposure` shouldn't crash, should return `0`.
- An order that's already `"cancelled"` gets `DELETE`'d again — what should happen? (No single right answer — decide and be ready to explain.)
- All orders for a ticker get cancelled — does `/orders/summary`'s breakdown show `0`, or omit the ticker entirely? Think about which is more useful to a caller.

### Wrap-up discussion (~5 min, no coding)
- How would `status` change if you also needed to support partial fills (an order partially executed, partially still open)?
- If two requests tried to cancel the same order at the same time, what could go wrong with your current in-memory approach?
