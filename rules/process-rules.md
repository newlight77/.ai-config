# Process Rules

**Mandatory** for every repository of the workspace. Rule numbers are those of `generic-rules.md`.

## Evidence, commits and reporting

**Rule 10.** **Evidence captured**: Use Evidence Template (`.ai-config/skills/evidence.md`).

**Rule 11.** **Fail-safe**: If constraints cannot be met, stop and ask for guidance.

**Rule 12.** **Commit**: Before committing, ensure all evidence is checked. Use **Conventional Commits** with a domain scope: `type(domain/context)/area: imperative summary` (`area` is one of the project's areas; Kapita: `backend` | `web` | `testing` | `docs` | `cursor`); blank line, then a **body** with description, then a `Refs: <ticket-id>` footer when the change has a ticket (`dev-conventional-commit-rules.md`). Full spec and examples: `.ai-config/hooks/session-context.md` (Commit messages) and `.ai-config/skills/evidence.md`. One small atomic commit per repository and per step; never push without being asked.

**Rule 23.** **Say clearly what the user has to do or decide**: In every report, plan and status update, separate what the agent did from what is waiting on the user, and put the second part where it cannot be missed. Use two explicit labels: **You do** (an action only the user can take: a secret or setting in GitHub or the cluster, a credential, a permission, a push or release the agent was not allowed to do, something to check in a browser) and **You decide** (a choice the agent should not make: scope, a security or policy trade-off, a production change, a new dependency). Under each label say exactly what, where (file, setting or URL) and, for a decision, the options in the format below. Name the consequence of waiting when there is one. **Format of a decision:** one numbered question per decision, then lettered options (A, B, C) with the recommended one first and marked "(Recommended)"; each option gets one line saying what it means and its main trade-off or cost; give a one-line reason for the recommendation; two to four options, never an open question; when several decisions are pending, number them so that one short reply can answer all (for example "1A 2B"). The same applies when the agent stops mid-task to ask: it states the options and its recommendation, not only the question. Never bury these in the middle of a long summary, never leave a pending question implied, and never present "nothing needed from you" unless that is true. A list of open items states for each who owns it (agent or user). Evidence, tests and commits still follow rules 10 and 12.
