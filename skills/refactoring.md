# Refactoring Skills

Placement and decomposition: [`rules/frontend-rules.md`](../rules/frontend-rules.md); boundaries: [`rules/architecture-rules.md`](../rules/architecture-rules.md). Validate with sanity and regression tests.

**When to use:** Extraction, splitting modules, migrations, moving code between layers.

- Minimal diffs; avoid unrelated formatting changes
- Split large modules (routes, repositories) by responsibility
- **New web context package:** include `vitest.config.mts` and `test/support/test-router.tsx` (when routed UI is tested) at scaffold time — see `testing.md` § *Web frontend Vitest conventions*
