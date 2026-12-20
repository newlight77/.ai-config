# Testing Rules

**Mandatory** for every repository of the workspace (generic rules 8, 13 and 24). A repository's own coverage rule
(`kapita-testing-rules.md`, `shipdeck-testing-rules.md`) **overrides** the coverage values here.
Method, scope of each suite and conventions: `.ai-config/skills/testing.md`.

## Tests with every change

Add or update tests as applicable (rule 8). Unit test paths **mirror `src`** (`tests/unit/driven/spi/user/test_user_repository.py`).
Raise domain coverage with more use case tests, never with domain unit tests or by moving them into the use case
folder. A new web context is scaffolded with `vitest.config.mts` and `test/support/test-router.tsx` (`testing.md`
§ *Web frontend Vitest conventions*).

## Test suites

Suites are grouped in folders: `unit/`, `use_case/` (web: `use-case/`), `feature/`, `ui/` (frontend),
`sanity/` and `contract/`.

- Every context has unit, use case and feature tests.
- Every `svc-*` and `app-*` also has sanity and contract tests, because it is a deployed, running service.
- UI tests are for the frontend, where there are components or pages.
- A change to a package that lacks a required suite adds it for the behavior it touches.
- Rust (`backend-rust/`): feature tests are currently `tests/feature_*.rs` files.

## Coverage

Default minimums, per level and per package:

| Platform | Unit | Use case | Feature | UI | Sanity | Overall |
|---|---|---|---|---|---|---|
| Backend | 50% | 50% | 50% | — | 80% | 70% |
| Web | 40% | 40% | 40% | 50% | 60% | 50% |

- Overall is the merged coverage of all levels of a package.
- Contract tests have no coverage minimum: they must exist and pass.
- A new or changed package meets these minimums; never lower one to make a build pass.

## Unit test scope

Skill: [`testing.md`](../skills/testing.md).

**Unit** tests cover **configuration**, **driver** (inbound) adapters, and **driven** (outbound) adapters, plus **narrow exceptional cases** that belong at adapter boundaries (parsing, mapping, error translation, wiring)—still **not** the domain core.

**There are no unit tests against the domain:** do not unit-test `domain/` entities, value objects, domain **services**, ports as types only, or use case classes in isolation. Domain behavior and orchestration are asserted through **use case tests** (and broader tests where applicable).

## Use case test isolation

Skill: [`testing.md`](../skills/testing.md).

Use-case tests exercise the **real** use-case class and substitute **all ports** with fakes or mocks so there is no real network, database, or production adapter I/O.

- **Backend:** Fakes in `tests/use_case/conftest.py`; **pytest fixtures** inject them (per-test scope); optional `@pytest.mark.use_case` in some `pytest.ini` files.
- **Web:** `test/use-case/` with Vitest; fake repositories or mocked ports.
- **Mobile:** `test/use_case/` with Dart fakes or mocks; no real Dio / platform storage in that suite.

## Feature test scope

A **feature** test runs a flow across hexagons inside one bounded context (`tests/feature/`), with the real database
or HTTP stack the package defines. On the frontend it also covers component and page behavior.

## UI test scope

A **UI** test asserts component and page behavior (`test/ui/`, frontend only).

## Sanity test scope

A **sanity** test is a smoke flow of a whole `svc-*` or `app-*` (`backend/apps/<app>/tests/sanity/`): it starts and
serves its main routes. It stays hermetic, with no live network.

## Contract test scope

A **contract** test keeps what a `svc-*` or `app-*` serves equal to its reviewed snapshot
(`tests/contract/baselines/`), and checks that every operation it calls on another service is in that service's
snapshot.

## Robot end-to-end vocabulary

**Rule 13.** **Robot E2E vocabulary**: Functional Robot suites under `testing/e2e/backend/` use **business-domain language** in test-case titles, `[Documentation]`, and keywords invoked from test cases (no URLs, HTTP codes, or wire-format jargon there). Technical calls belong in `libraries/ApiLibrary.py` and resource keyword bodies. See the Robot Framework E2E section in `.ai-config/skills/testing.md`.

## Practices

- **Web interactive surface hover:** assert panel/list CSS classes in UI/feature tests; do not add hover checks to Robot suites (see the project's design-system doc)
- Exclude storybook/story files from coverage
- Use fakes/mocks; avoid flaky external services
- For analytics/tracking changes: unit-test adapter/config wiring where needed; assert product behavior in **use case tests** with mocked clients

## Robot suites

**Targets:** point suites at `local`, `dev` or `staging` of the product, never at production hosts or the production stage. A target guard (`libraries/target_guard.py`) and the test tool refuse a production target; do not work around them.

- **Domain language in test suites (`*.robot` Test Cases and Settings)** – Use **only business / functional vocabulary**: actor intent, outcomes, and product terms. **Do not** put URLs, HTTP status codes, header names, JSON field names, OpenAPI, BFF, or wire-format acronyms in scenario titles, `[Documentation]`, or keyword names invoked from test cases.
- **Domain-oriented keyword names in resource files** – Keywords exposed for test cases should read like capabilities or assertions in the product language (e.g. `User Requests Strategy Simulation For Symbol`, `Past Simulations Should Include The New Simulation`). Implementation may still call `ApiLibrary` and paths inside the keyword body; keep that detail out of the test-case layer.
- **Technical vocabulary in libraries** – HTTP calls, status checks, JSON key access, and low-level assertions belong in `libraries/ApiLibrary.py` (and one library per separate service base URL, so keyword names do not clash in the same suite). Technical detail may also live in the *bodies* of resource keywords, not in test-case text.
- **Resources per domain** – One resource file per context (`base.robot`, `authentication.robot`, …).
- **Tests hit real services** – Validate end-to-end flows against running backends; tolerate optional dependencies where documented via `Pass Execution If` with **business** skip messages.
- **Ephemeral test-data teardown** – Suites that create throwaway users register them during the test and clean them at **Test Teardown** through a shared teardown resource; registration happens immediately after signup so failed mid-test cases still clean up. The cleanup route is token-gated and disabled in production; seeded personas are never deleted. Make local skipping and strict CI failure switchable by environment variables.

## Web Vitest (never)

- `vitest.config.ts` or `vitest.sanity.config.ts` in new packages
- Raw `<MemoryRouter>` / `<BrowserRouter>` in test files
- One-off `future={{ v7_startTransition: true, … }}` on routers in individual tests
- One-time migration scripts instead of scaffolding correctly up front
