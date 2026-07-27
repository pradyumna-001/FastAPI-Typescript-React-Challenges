# Live Coding Challenge: Portfolio Positions API

**Duration:** 45 minutes
**Stack:** Python + FastAPI (in-memory storage — no database required)

## Scenario

You're building a small API for an asset management platform that tracks a client's portfolio positions (the stocks, bonds, or funds they hold) and reports the portfolio's current value.

You don't need a database — a list or dict in memory is completely fine. We're focused on your API design, business logic, and code clarity, not persistence.

## Data model

A `Position` represents one holding:

```
id: int
ticker: str            # e.g. "PETR4"
asset_class: str        # "equity", "fixed_income", or "fund"
quantity: float          # units held
avg_price: float          # price paid, per unit
current_price: float       # current market price, per unit
```

## Part 1 — Core CRUD (suggested: ~15 min)

Implement:

- `POST /positions` — create a position. Validate that `quantity > 0` and both prices are `> 0`.
- `GET /positions` — list all positions.
- `GET /positions/{id}` — get a single position. Return a 404 if it doesn't exist.
- `DELETE /positions/{id}` — remove a position.

## Part 2 — Business logic (suggested: ~15 min)

- `GET /positions/{id}/pnl` — return the position's unrealized profit/loss:
  - `pnl = (current_price - avg_price) * quantity`
  - `pnl_percent = (current_price - avg_price) / avg_price * 100`
- `GET /portfolio/summary` — return an aggregate view of the whole portfolio:
  - total market value: `sum(current_price * quantity)` across all positions
  - total P&L across all positions
  - a breakdown of market value grouped by `asset_class`

## Part 3 — Edge cases (suggested: ~7 min)

Think through and handle:
- An empty portfolio — `/portfolio/summary` shouldn't crash, it should return sensible zeros.
- Any calculation that could divide by zero.
- Two positions with the same ticker — decide how you want to handle this (merge them, allow both, reject the second) and be ready to explain your reasoning. There's no single correct answer here.

## Wrap-up discussion (~5 min, no coding)

Be ready to briefly discuss:
- How would you persist this data in a real production system?
- If this portfolio grew to 10,000+ positions and `/portfolio/summary` got slow, what would you look at first?

## What we're looking for

- Correct, idiomatic use of FastAPI and Pydantic (request/response models, status codes, path/query params)
- Clean code organization, even under time pressure
- Getting the P&L and aggregation logic right
- Noticing and handling edge cases without needing to be told
- Clear communication — narrate your thinking and ask questions if the spec is ambiguous

## Tips

- Don't worry about authentication or a real database — that's out of scope for this exercise.
- If you finish Part 1 early, move straight to Part 2 — that's where most of the signal is.
- Optional stretch goal (only if you have time left): add a `GET /positions?asset_class=equity` filter to the list endpoint.

Good luck!
