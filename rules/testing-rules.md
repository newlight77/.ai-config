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
