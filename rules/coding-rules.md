# Coding Rules

**Mandatory** for every repository of the workspace (generic rule 26). Read the section of the area you change; the skill named in it says how.

## Makefile

Skill: [`makefile.md`](../skills/makefile.md).

- **Verbs are fixed** — do not introduce new top-level verbs; extend existing groups with `<verb>-<component>`.
- **Aggregates call sub-targets** — `make test` expands to `make test-unit test-use-case test-feature test-sanity`; it does not duplicate logic.
- **`PACKAGE=` targets** operate on one package directory relative to the repo root; the path is passed verbatim to the underlying tool.
- **No implicit env loading in Makefile** — each target explicitly references the correct env file; `export` at the top of the Makefile is banned.
- **CI never calls `run-*`, `docker-up`, or `seed-*` against production** without an explicit guard variable.
- **Timing wrappers** — `test-*`, `format-*`, `lint-*` are wrapped by `scripts/make/make_timing/make-timing.mk` to print durations.

## Environment files

Skill: [`env-files.md`](../skills/env-files.md).

- **`template` files are committed**; all files containing real credentials are `.gitignore`d.
- **`local` overrides `template`**: load `<kind>.<component>.template.env` first, then `<kind>.<component>.local.env` to override.
- **Component prefix matches kind**: `bff-*` for BFF apps, `web-*` for SPAs, `svc-*` for services, `seed-*` for seed scripts.
- **For tool namespaces, only `template` and `local` qualifiers exist alongside the namespace value** — there is no `dev`/`staging` variant because there is no dev/staging instance.
- **One file per (kind, component, namespace) tuple** — never combine stages in one file.

## Bug finding

Skill: [`bug-finding.md`](../skills/bug-finding.md).

- Do not claim a bug is critical without a trigger scenario.
- Do not open a PR unless highly confident the bug is real **and** the fix is correct **and** the user requested a PR/commit.
- If no critical bug is found, post a short **"no critical bugs found"** summary with what was scanned. This is the expected outcome most of the time.

## Shell, lint, scripts and generated files

**Rule 16.** **Agent shell (non-interactive)**: When the agent runs shell copies on macOS, use `/bin/cp -f` (not `cp -f`) to avoid `cp -i` overwrite prompts; agent terminals cannot accept interactive `y/n` input. See `.ai-config/skills/shell.md`.

**Rule 18. Lint before finishing** (web; backend: rule 17 in `backend-rules.md`). Fix every error before ending the turn or committing:
- **Web** (18; `.ts`, `.tsx`, `.css`, tests): `make -C frontend-web lint-package PACKAGE=…`; `type-check` when TypeScript changed; verify the app build when Tailwind `@apply` CSS changed (`web.md`).

**Rule 20.** **Python-first scripts**: New repo utilities under `scripts/` should be Python (`python3 scripts/<domain>/<tool>/<tool>.py`, with a `README.md` in the tool folder) with tests in `scripts/tests/` when logic is non-trivial. Shell is acceptable only for thin Makefile glue, required executable hooks, or documented legacy helpers. See `.ai-config/skills/scripts.md`.

**Rule 21.** **Build-time generated files are never committed**: Anything a build step generates or copies from a monorepo original is a *transient build material* — produced during the build, baked into the image, and not needed afterwards. Untrack it (`git rm --cached`) and add it to `.gitignore`; never commit the refreshed copy; edit the original, never the copy. **Distinguish this from committed generated artifacts** — files a manual `make` target produces that are *inputs* to a build (for example an architecture map JSON or a releases timeline). Those stay tracked because the build copies them in rather than producing them, and CI guards their freshness with a `--check` mode. The test is whether the build produces the file or consumes it. See `.ai-config/skills/scripts.md`; the documentation bundle is the reference case (`shipdeck/.ai-config/skills/shipdeck-documentation-tube-skills.md`).

## Scripts

- **Layout:** one folder per tool, **`scripts/<domain>/<tool>/<tool>.py`**, with a `README.md` beside it (purpose, pre-requisites, usage, impacts). Group tools by domain (for example `architecture`, `backend`, `ci`, `deploy`, `docs`, `git`, `make`, `testing`); add a domain only when none fits. A tool that imports another adds that tool's folder to `sys.path` explicitly.
- **Default:** implement new repo utilities as **`python3 scripts/<domain>/<tool>/<tool>.py`** (stdlib when possible; match the patterns of the existing tools).
- **Shell exceptions:** thin Makefile glue, hooks that must be executable shell, platform-specific one-liners, or documented legacy helpers — do not rewrite those without a concrete need.
- **Tests:** add `scripts/tests/test_<name>.py` (unittest) for non-trivial script logic. Doc generators may keep tests in `scripts/docs/tests/`.
- **Docs:** add or update the tool's `README.md` and its row in `scripts/README.md` when adding a script or changing CLI subcommands.

## Disk space: old build outputs

**Rule 27. Clean up builds that are no longer used**, anywhere under the workspace, to free disk space.

- **When:** at the end of a task that built something; before a large build when the disk is short (`df -h .`); and whenever a build or Docker fails for lack of space.
- **What goes:** what you built for a task that is finished (temporary site builds, throwaway build folders, worktrees you added, test containers, networks and images you created); and older outputs that nothing uses any more: Rust `target/`, `dist/`, `coverage/`, tool caches.
- **How:** use the repository's `make clean` (or `clean-<component>`) where it has one. Elsewhere remove only build output folders; a `target/` is one only next to a `Cargo.toml`.
- **Still in use:** check first that no build, test run, server or other session is using the folder or container. Keep the outputs of work in progress, since removing them costs a full rebuild.
- **Never:** source files, `.env*` files, `node_modules` and `.venv` (rule of `clean`), Docker volumes or databases, a worktree with uncommitted changes.
- **Not yours:** ask before removing anything you did not create, other than what `make clean` covers in the repository you are working in, and before any machine-wide prune (`docker system prune`).
- **Report** what was removed and how much space it freed.

## Make target behaviour

- `install`: idempotent; safe to re-run. No side effects beyond the local virtualenv / `node_modules`.
- `build`: produces deterministic artefacts; does not start a server; does not touch the database.
- `run`: uses `.env.<kind>.<component>.local.env` when present, falls back to `.template.env`. Never used in CI.
- `test`: tests never write to production or staging; they never depend on the cluster being up. The `test` aggregate must be safe to run on CI without extra setup beyond `install`.
- `seed`: reads credentials from `seed.<seed-<namespace>|seed-<component>>.<namespace>.env`; must be idempotent or provide a matching `*-clear` target. Never seeds `prod` without explicit opt-in (`CONFIRM_PROD=true`).
- `format`: `format` modifies files; `format-check` exits non-zero if anything would change. CI always calls `format-check`.
- `lint`: `lint` must be zero-exit on a clean tree. `lint-fix` is local-only; CI calls `lint` without fix.
- `migrate`: never run against `prod` without a backup checkpoint. Migration targets read the DB URL from the env file for the active namespace.
- `docker`: `docker-up` uses the default `docker-compose.yml`; e2e variants use `docker-compose.e2e.yml`. CI uses `docker-compose.e2e.ci.yml` (no host-mount volumes, amd64 pinned).
- `clean`: `clean` must never touch source files or `.env` files.
