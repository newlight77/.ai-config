# Generic Rules

**Mandatory** — applies to every AI coding assistant (Cursor, Claude Code, and similar) working in any repository of the workspace. Injected into Cursor sessions via the thin stub at `.cursor/rules/`. The project layers add their own rules on top: `kapita/.ai-config/rules/kapita-rules.md` (product) and `shipdeck/.ai-config/rules/shipdeck-rules.md` (tools and platform). This file holds the core rules and the index of the others; rule numbers are stable, so "rule 12" or "rule 21" resolves through the index.

## Core rules

1. **Analysis check**: Ensure understanding of the task.
2. **No speculation**: Inspect the repository and relevant files before making claims.
3. **Specification check**: Align with requirements and business needs (the project's product skills, indexed by its skills index).
4. **Code change**: Respond to specifications and technical/functional requirements.
5. **Minimal diffs**: Keep changes focused, avoid unrelated refactors.

## Rule groups

Read the files of the areas you touch; `process-rules.md` applies to every change.

| File | Covers | Rules |
|------|--------|-------|
| `process-rules.md` | evidence, fail-safe, commits, reporting | 10, 11, 12, 23 |
| `architecture-rules.md` | system design, data ownership, hexagonal and atomic layers | 6, 25 |
| `testing-rules.md` | suites, coverage, Robot vocabulary | 8, 13, 24 |
| `observability-rules.md` | propagation, logging, analytics privacy | 9 |
| `dev-conventional-commit-rules.md` | commit types, ticket footer, breaking changes, review comments | 12 |
| `logging-rules.md` | log message format, entry and exit, levels, masking | 29 |
| `spec-rules.md` | specs and reviews | 26 |
| `backend-rules.md` | backend stack, code, lint | 17, 26 |
| `coding-rules.md` | shell, web lint, scripts, generated files, Makefile, env files, bug finding, disk cleanup | 16, 18, 20, 21, 26, 27 |
| `frontend-rules.md` | design system, placement, Figma | 7, 14, 15, 26 |
| `operations-rules.md` | infrastructure as code, cluster | 22, 26 |
| `security-rules.md` | security scan, secure by design, AI config and prompts | 28 |
