## Challenge 03: Portfolio Positions & P&L

**Scenario:** Build a small **portfolio service** for an asset-management desk. The service ingests *trade executions* (filled orders, not just placed orders like in challenge 02), maintains a **positions ledger** per client, and computes **mark-to-market P&L** against a price feed. Risk and reporting will live in later challenges.

This is a standalone domain. Do **not** extend the orders API from challenge 02 — but you may reuse mental models (Pydantic `Literal`, `Field(gt=0)`, soft-cancel patterns).

### Data model

```
Client:
- id: int

Ticker:
- symbol: str              # e.g. "PETR4"
- name: str                # e.g. "Petrobras PN"

PriceQuote:                 # simulated market data, one row per ticker per day
- symbol: str
- as_of: str               # ISO-8601 date "2026-08-01"
- price: float             # closing price (> 0)

Execution:                  # a confirmed fill of an order
- id: int
- client_id: int
- symbol: str
- side: Literal["buy","sell"]
- quantity: int            # filled shares (> 0)
- price: float             # fill price (> 0)
- executed_at: str         # ISO-8601 datetime

Position:                   # derived from executions, per (client, symbol)
- client_id: int
- symbol: str
- quantity: int            # net shares held (sells subtract)
- avg_cost: float          # weighted-average cost basis (>= 0)

PnL:                       # response model for the P&L endpoint
- client_id: int
- as_of: str
- total_market_value: float
- total_unrealized_pnl: float
- positions: list[PositionPnL]

PositionPnL:
- symbol: str
- quantity: int
- avg_cost: float
- last_price: float
- market_value: float
- unrealized_pnl: float
```

### Part 1 — Core CRUD (~15 min)

- `POST   /clients`                — create a client. `id` is auto-assigned.
- `GET    /clients`                — list all clients.
- `POST   /tickers`                — create a ticker. Reject duplicate `symbol`.
- `POST   /prices`                 — upsert a price quote (one per `(symbol, as_of)`).
- `POST   /executions`             — record a fill. Validate `client_id` and `symbol` exist.
- `GET    /executions`             — list executions, optional `?client_id=...` filter.

### Part 2 — Business logic (~15 min)

- `GET /clients/{client_id}/positions` — derive and return the current positions ledger for a client from their executions. **Long-only by convention: a sell that exceeds the held quantity is rejected with 422** (no short-selling). Compute `avg_cost` as the weighted-average cost basis of *open* (remaining) shares; sells reduce `quantity` but do NOT alter `avg_cost`.
- `GET /clients/{client_id}/pnl?as_of=YYYY-MM-DD` — compute mark-to-market P&L for the client as of the given date. Each position uses the **latest available `PriceQuote` for that symbol on or before `as_of`**. Missing price for a held position → that position is **excluded from totals** (do not crash; document this in the response).
- `GET /portfolios/summary?as_of=YYYY-MM-DD` — aggregate across all clients: `total_market_value`, `total_unrealized_pnl`, and a `breakdown_by_client: dict[int, float]` of unrealized P&L keyed by `client_id`.

### Part 3 — Edge cases (~7 min)

- Two executions for the same `(client, symbol)` on the same day — `avg_cost` must reflect the weighted average. Verify with a 2-buy + 1-sell sequence by hand.
- A sell that would make `quantity` go negative — **reject at write time**, not at derive time. What status code?
- `GET /clients/.../pnl` with an `as_of` earlier than any price quote for a held ticker — return a 200 with `positions: []` and zero totals, **or** a 422 saying "no market data." Decide and document.
- A `PriceQuote` arrives *after* executions — `avg_cost` should still be based on executions only, never on quotes.

### Wrap-up discussion (~5 min, no coding)

- How would you handle **realized P&L** when a position is fully sold? (Hint: `realized = sell_price - avg_cost_at_sell_time`, summed across sells.)
- Why does `avg_cost` not change on sells? (Think about what "cost basis" means after a partial sale.)
- If two clients execute the same `symbol` at the same minute, your code is fine — but in production, what's the locking primitive you'd want on the position row?

---

### Difficulty

Same tier as challenge 02. CRUD is straightforward; the interesting parts are:
1. **Derived state** — `Position` is computed from `Execution`s, not stored. Be ready to explain why.
2. **Weighted-average cost basis** with sells that don't alter the average.
3. **Time-aware lookups** — "latest price on or before `as_of`" is a classic data-engineering trap.
4. **422 vs 200-with-empty** — picking the right contract for missing market data.

Time-box: ~35 min total. If you finish early, write `TestClient` cases for: weighted avg, sell-rejected-when-short, P&L with a missing quote (excluded), and duplicate-ticker rejection.
