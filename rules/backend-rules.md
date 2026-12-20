# Backend Rules

**Mandatory** for every repository of the workspace (generic rule 26). Skill: [`backend.md`](../skills/backend.md). Layering and ports: `architecture-rules.md` B1–B5. Each project layer adds its own specifics (Rust in Shipdeck: `shipdeck-rust-rules.md`).

## Stack

- **V1:** Python with Poetry, FastAPI, async SQLAlchemy with psycopg, in `backend/`.
- **V2:** Rust (axum, SQLx) in `backend-rust/`.

## Code

- Use existing domain/use-case/adapter folder conventions; maintain context boundaries
- Explicit error types at boundaries; do not leak internal errors to API/UI
- Retry/timeout policies in adapters where required
- Consistent response envelopes for success/error; document contract changes in docs/api

## Lint before finishing

**Rule 17.** **Backend** (Python in `src/`, tests or `scripts/`): package lint, ruff and mypy. Hooks track the touched packages (`backend.md` § *Lint before finishing*).

**Rust (V2):** `make lint-rust WORKSPACE=backend-rust PACKAGE=…` and `make format-rust WORKSPACE=backend-rust`; fix all clippy warnings.
