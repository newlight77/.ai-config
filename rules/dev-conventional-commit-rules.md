# Conventional Commit Rules

**Mandatory** for every repository of the workspace. Details rule 12 (`process-rules.md`).
How-to: `.ai-config/skills/conventional-commit-skill.md`.

We strictly follow the Conventional Commits specification, for clear git histories and automated changelogs.

## Format

    <type>(<domain/context>)/<area>: <short imperative summary>

    [optional body explaining WHY and WHAT]

    [optional footers, e.g. BREAKING CHANGE or references]
    Refs: <ticket-id>

- `domain/context`: the bounded domain or slice; `area`: where the change lands, as the repository defines it.
- `Refs:` names the ticket (for example `SEC8`, `R6.20`, `SPEC-<CODE>-<NNN>`). No ticket: no footer.

## Types

| Type | Use for |
|---|---|
| `feat` | A new feature |
| `fix` | A bug fix |
| `build` | Build system, Gradle configs or dependencies |
| `chore` | Maintenance that modifies no source or test file |
| `ci` | CI/CD configuration (GitLab CI, Dockerfiles) |
| `docs` | Documentation only |
| `style` | No effect on logic: formatting, whitespace, semicolons |
| `refactor` | Code change that neither fixes a bug nor adds a feature |
| `perf` | Performance or latency |
| `test` | Adding missing tests or updating existing ones |

## Breaking changes

- Put `!` before the colon: `feat(subscription/offer)/backend!: modify the contract of user subscription`.
- Add a `BREAKING CHANGE:` footer with the incompatibility and the migration steps.

## Conventional Comments in code reviews

Start each review comment with one of these:

| Emoji | Meaning | Description |
|---|---|---|
| 🚫 | Blocking | Must be addressed before merge (security vulnerability, broken test) |
| 🚨 | Issue | Functional bug, regression risk or violation of an architecture rule |
| ⚠️ | Warning | Potential risk, performance bottleneck or edge case |
| 💡 | Suggestion | Alternative or cleaner approach (non-blocking) |
| ❓ | Question | Request for clarification or explanation |
| 💬 | Thought | Idea, reflection or future improvement |
| 🥜 | Nitpick | Minor style, typo or aesthetic detail (safe to ignore) |
| ✨ | Polish | Minor cleanup that makes the code more elegant |
| 🔥 | Remove | Dead code, obsolete comment or unused import to delete |
| 👏 | Praise | Elegant design, clean tests or great work |
