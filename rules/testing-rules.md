# Testing Rules

**Mandatory** for every repository of the workspace (generic rule 24). A repository's own coverage rule
(`kapita-rules.md` rule 12, `shipdeck-rules.md` rule 16) **overrides** the coverage values here.
Method, scope of each suite and conventions: `.ai-config/skills/testing.md`.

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
