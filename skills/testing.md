# Testing Skills

**When to use:** Adding/updating tests, coverage, Robot Framework, CI test workflows.

**Entry point:** the workspace `AGENTS.md`. Strategy source of truth: the project's `docs/testing/Testing-Strategy.md` (see [`canonical.md`](../canonical.md)). **Coverage requirement:** [`rules/testing-rules.md`](../rules/testing-rules.md), overridden by the coverage rule of the repository (`kapita-testing-rules.md`, `shipdeck-testing-rules.md`); how it is measured and enforced: the project's `docs/testing/Coverage-Thresholds.md` where it exists (lcov filters, `COVERAGE_ENFORCE`). Project-specific suites and scenario catalogs live in the project's own testing skill (Kapita: `kapita-testing.md`). Tool-side testing (functional-test catalog, stages): see the Shipdeck test tube skill (`enabler-test-tube-skills.md`).

## Strategy

Scope and suite folders: [`rules/testing-rules.md`](../rules/testing-rules.md).

- **Sanity:** run via `make test-sanity` / `make test-sanity-package PACKAGE=...` from `backend/`
- Robot Framework: end-to-end functional validation when user-facing behavior changes

## Layout (must mirror `src`)

- Under `tests/unit/` (or `test/unit/`), **mirror** the same relative paths as production code: `driver/`, `driven/`, config, and shared non-domain libs as applicable.
- **Example (backend):** implementation `src/.../driven/spi/user/user_repository.py` → tests `tests/unit/driven/spi/user/test_user_repository.py` (not `tests/unit/domain/...`).
- **Backend coverage scope:** unit runs omit `domain/use_cases`, `domain/use-cases`, and `domain/ports`; use-case runs omit `driver/` and `driven/`; feature and sanity measure the full tree. Config: `backend/scripts/coverage/*.ini`, applied by `make test-*` via `--cov-config`. Web/mobile use the same omit rules via `scripts/testing/coverage_scope/coverage_scope.py` (Vitest exclude + lcov filters).
- Stack-specific roots (`tests/`, `test/`, `test/use-case` vs `test/use_case`) follow each package’s Makefile/CI; the **shape** under `unit/` still matches `src`.

## Robot Framework E2E (testing/e2e/backend/)

**Rules (mandatory):** [`rules/testing-rules.md`](../rules/testing-rules.md). Consult the scenario catalog (`docs/testing/Test-Scenarios.md`) first and add scenarios there before writing suites.

**Index:** `testing/README.md` (Makefile entrypoints, link to `testing/e2e/backend/README.md`, vocabulary summary).

## Robot Framework E2E UI (testing/e2e/web/)

**Index:** `testing/e2e/web/README.md` (Browser library, Makefile, `todo` / `ui-ready` tags, CI workflow).

A **postToolUse** hook applies the same **business-domain vocabulary** rules to `testing/e2e/web/**/*.robot` as for backend API suites.

1. **Mirror backend scenarios** — Each `functional-testing-*-api.robot` has a `functional-testing-*-ui.robot` counterpart; scaffold them with the project's scaffold script (preserve implemented cases without `todo` unless `--force`).
2. **Page resources** — `resources/pages/*.robot` hold selectors and navigation; name keywords in product language. Prefer stable `data-testid` on app flows as groups are implemented.
3. **Hybrid setup** — `resources/api-setup.robot` may seed users or read state via the API when faster than pure UI; keep API detail out of test-case text.
4. **Test-data teardown** — The UI teardown keyword clears ephemeral users through the shared teardown resource.
5. **CI** — `robot --exclude todo`; remove `todo` and add `ui-ready` when a case is implemented and expected to pass.

## Web frontend Vitest conventions

Applies to every **new or existing** `frontend-web` package/app with Vitest (contexts, capabilities, `core-ui`, app shells).

### New web context checklist (mandatory at scaffold time)

When creating a domain/capability package or a routed app, set this up **before** the first UI/feature/sanity test — not as a follow-up migration.

1. **`vitest.config.mts`** — copy/adapt from a sibling context. Do **not** add `vitest.config.ts`.
2. **`test/setup.ts`** — jest-dom matchers + RTL `afterEach(cleanup)` for jsdom suites (see existing contexts).
3. **`test/support/test-router.tsx`** — required when any test renders routed pages/components (see canonical shape below). Optional for packages with only unit/use-case (node) tests.
4. **`vitest.sanity.config.mts`** — when `test/sanity/` exists; point `package.json` / Makefile scripts at `.mts`.
5. **Test imports** — UI/feature/sanity tests import `TestMemoryRouter` / `TestBrowserRouter` from `test/support/test-router`; keep `Route`, `Routes`, hooks from `react-router-dom` as needed.
6. **Shared render helpers** — a router-wrapping render helper must wrap `TestMemoryRouter`, not `MemoryRouter`.
7. **Production parity** — app shells use the same v7 `future` flags on `BrowserRouter` (in the app's `app.tsx`); test flags live only in `test-router.tsx`.

**Reference packages:** pick two or three existing contexts of the project that already follow this checklist (Kapita: see `kapita-testing.md`).

### Vitest config (ESM)

- Use **`vitest.config.mts`** and **`vitest.sanity.config.mts`** — not `.ts`.
- Loading `.ts` configs triggers **“The CJS build of Vite's Node API is deprecated”** under Vitest.
- In coverage excludes, list `'**/vitest.config.{ts,js,mts}'`.
- Makefile / `package.json` sanity scripts must pass `--config vitest.sanity.config.mts` when overriding the default config.

### React Router in UI / feature / sanity tests

Production apps opt into React Router v7 future flags on `BrowserRouter` (in the app's `app.tsx`). Tests must match so Vitest does not emit future-flag warnings and behavior stays aligned.

**Per package/app that renders routed components in tests:**

1. Add **`test/support/test-router.tsx`** (canonical shape below — copy verbatim when creating a new context).
2. Import **`TestMemoryRouter`** / **`TestBrowserRouter`** from that helper — **never** raw `MemoryRouter` / `BrowserRouter` in test files.
3. Keep other router imports (`Route`, `Routes`, hooks) from `react-router-dom` as needed.
4. Shared render helpers (e.g. a `withRouter` helper) must wrap children with **`TestMemoryRouter`**, not `MemoryRouter`.

**Canonical `test/support/test-router.tsx`:**

```tsx
import React from 'react';
import {
  BrowserRouter,
  MemoryRouter,
  type BrowserRouterProps,
  type MemoryRouterProps,
} from 'react-router-dom';

export const REACT_ROUTER_FUTURE_FLAGS = {
  v7_startTransition: true,
  v7_relativeSplatPath: true,
} as const;

export function TestMemoryRouter(props: MemoryRouterProps) {
  return <MemoryRouter future={REACT_ROUTER_FUTURE_FLAGS} {...props} />;
}

export function TestBrowserRouter(props: BrowserRouterProps) {
  return <BrowserRouter future={REACT_ROUTER_FUTURE_FLAGS} {...props} />;
}
```

**Import path:** from `test/<layer>/…/<file>.test.tsx`, import relatively (e.g. `../../../../../support/test-router` — one `../` per directory under `test/`, excluding the file itself).
