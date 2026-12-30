# Using several agents

Decided 2026-12-30. Goal: efficiency, productivity and quality, kept lean.

**The working agent verifies its own work, CI is the independent check, and a fresh `reviewer` is called only for
risky changes.** Built-in `Explore` locates code, contracts, specs and ADRs when that keeps the main context small.

## When to call `reviewer`

Before committing a change that touches:

- sign-in, sessions, permissions or ownership checks;
- payments or subscriptions;
- database schemas or data migrations;
- a boundary between bounded contexts or services (a new or changed contract).

Not for text, styling, documentation or a routine port step. The agent is `repos/.claude/agents/reviewer.md`; it
reads only, by instruction.

## Why no other agents

- **No verifier:** the working agent already runs lint, tests and architecture checks, and CI runs checks again. A
  second agent would repeat the same commands.
- **No parity checker:** comparing V2 with V1 is part of the port step itself.
- **No role chain** (product owner, architect, developer, tester): Anthropic advises splitting by the context a task
  needs rather than by role; that knowledge is already in the rules and skills.
- **No agent team:** experimental, off by default and costly in tokens.

## Limits on parallel work

- `isolation: worktree` started from `repos/` copies only the workspace repository, without `kapita/`, `shipdeck/`
  and the others. For a second writer use `git -C <repository> worktree add`.
- One writer per repository.
- One heavy run at a time: the end-to-end stack uses fixed ports and the Rust builds take much disk.
- Hooks' session-start text and end-of-turn lint reminder are registered for the main session only.
- Start sessions from `repos/`, so the agent and the hooks are found.

## After a change to an agent

Run `aisecscan scan . --fail-on HIGH` and `python3 .ai-config/scripts/check_ai_files.py .` (rule 28).

## Sources

- [Claude Code: subagents](https://code.claude.com/docs/en/sub-agents)
- [When to use multi-agent systems](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them)
