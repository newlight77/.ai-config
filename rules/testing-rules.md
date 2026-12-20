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
