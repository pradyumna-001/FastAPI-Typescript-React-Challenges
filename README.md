# FastAPI-Typescript-React-Challenges

A hands-on collection of backend and full-stack coding challenges built around **FastAPI**, with planned extensions into **TypeScript** and **React**. Each challenge is a small, self-contained project designed to be solved, reviewed, and graded — not copy-pasted from a reference.

The goal is **interview preparation through deliberate practice**: write the code, break it, fix it, then compare it against a reference solution.

## Repository structure

```
.
├── README.md
├── client_order_api/          # Challenge 02 — brokerage order API (FastAPI)
├── portfolio-api-challenge/   # Portfolio API challenge
└── .opencode/
    └── skills/
        └── fastapi-tutor/     # Opencode skill: tutor mode for this repo
```

Each challenge folder follows the same shape:

```
<challenge>/
├── README.md / *.md           # Problem brief (data model, endpoints, edge cases)
├── main.py                    # Your solution (and/or starter scaffold)
└── solution.py                # Reference solution (read AFTER your attempt)
```

## How to use this repo

1. **Read the brief** in the challenge's `.md` file. Don't look at `solution.py` until you've shipped your own attempt.
2. **Implement** in `main.py`. Run with `uvicorn main:app --reload` and exercise every route.
3. **Review yourself.** Re-read your own code top-down and ask: does this boot? Does it 404 correctly? Did I leak validation through a free-form `str`?
4. **Compare** to `solution.py`. Note the design decisions you missed (not the syntax — the *why*).
5. **Write tests.** A challenge without `TestClient` cases is unfinished.

## The opencode tutor skill

This repo ships with an **opencode skill** at `.opencode/skills/fastapi-tutor/SKILL.md`. When opencode detects it, you can ask the assistant to:

- **explain** a concept (e.g. "explain Pydantic `Literal` vs `Enum` like I'm interviewing")
- **quiz** you (rapid-fire recall)
- **drill** you (written-answer practice with a rubric)
- **interview** you (mock interview — theory, live coding, system design, behavioral)
- **review** code you paste (never writes the fix for you — points at `file:line`)
- **plan** a study path

The tutor will **not** edit your application code. It will review, hint, and quiz — the implementation is yours.

## Difficulty tiers

| Tier | Targets | Example |
|---|---|---|
| L1 — Junior | recall + small examples | "What does `Depends` do?" |
| L2 — Mid | explain + compare | "When would you use `async def` vs `def`?" |
| L3 — Senior | design + tradeoffs | "Design a rate-limiting middleware." |

The early challenges sit at the L1→L2 boundary. Difficulty rises only after you consistently land 7/10+ on the first-pass review.

## Conventions

- **Python:** 3.11+, FastAPI, Pydantic v2, uvicorn. Tests use `fastapi.testclient.TestClient`.
- **Domain modeling:** prefer `Literal` / `Enum` over free-form `str`. Prefer `int` for share/quantity counts, `float` for notional money.
- **Status codes:** 201 on create, 204 on real delete, 404 on missing resource, 422 on invalid input, 409 on state-transition conflicts.
- **No bare `except`.** Ever.

## License

See `LICENSE`.
