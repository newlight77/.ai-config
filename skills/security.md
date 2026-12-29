# Security: scan AI configuration, build secure by design

**When to use:** changing AI configuration or prompts, adding a skill / hook / agent / MCP server, designing a feature that touches auth, user data, external input, secrets or dependencies. Mandatory part: rule 28 ([`security-rules.md`](../rules/security-rules.md)).

## 1. Scan AI configuration (aisecscan)

[aisecscan](https://github.com/jassics/aisecscan) is a static scanner. Install the version CI pins:

```bash
pipx install aisecscan==1.0.1
```

```bash
aisecscan scan .                                 # .claude/, .mcp.json, CLAUDE.md, skills
aisecscan scan . --include-user                  # also ~/.claude
aisecscan scan . --severity-threshold HIGH
aisecscan scan . --output sarif --output-file aisecscan.sarif
aisecscan scan . --fail-on HIGH                  # the gate: nonzero exit on HIGH+
aisecscan scan . --list-scanned                  # which files were really read
aisecscan list-checks
```

- Without `--fail-on`, any finding (even LOW) exits nonzero.
- Run it from the workspace root and from each repository you changed.
- Online runs send bundled dependency names and versions to OSV.dev; `--offline` skips that.
- `aisecscan probe` sends flagged content to the Anthropic API with your key: ask the user first.
- Raising the pinned version: read the release's changes, then update this file and every `security-ai-config.yml`.

### What it does not cover

**A green scan does not mean Cursor, Gemini, Copilot or ChatGPT configuration was checked.** Version 1.0.1 targets Claude Code; upstream lists other assistants as roadmap. It does not read `.cursor/`, `AGENTS.md`, `GEMINI.md`, rule files, prompt files or hook scripts. Run the workspace check for those (hidden characters, secrets, download-and-run commands; values are never printed):

```bash
python3 .ai-config/scripts/check_ai_files.py <repository>     # AI files only
python3 scripts/check_ai_files.py . --all                     # inside .ai-config
```

Silence a reviewed false positive on its line with `ai-scan: allow <reason>`. It matches known patterns only, so apply section 2 too. Files pasted or configured in ChatGPT or other web tools are not in the repository: check them where they live.

## Secret scan (Gitleaks)

CI runs [Gitleaks](https://github.com/gitleaks/gitleaks) 8.30.1 over the commits made after the `BASELINE` in each repository's `security-secret-scan.yml` (older history is not gated). Run it before committing:

**With `color.ui=always` in your git config, `gitleaks git` reads nothing and still reports success.** Export this first, and check that the output does not say `0 commits scanned` (`--staged` reports bytes instead):

```bash
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=color.ui GIT_CONFIG_VALUE_0=false
gitleaks git . --redact --no-banner              # committed history
gitleaks git . --staged --redact --no-banner     # staged changes only
gitleaks dir . --redact --no-banner              # working tree, ignored files included
```

- Always pass `--redact`, so a secret is not copied into logs or an agent's context.
- A real leak: revoke and rotate first. Removing the line leaves it in history; rewriting history needs the user's approval.
- A false positive: add its fingerprint to `.gitleaksignore` with a comment giving the reason (approval: rule 28).
- A clean result only means no known pattern matched.

## Code scan (Semgrep)

```bash
pipx run --spec semgrep==1.190.0 semgrep scan --config p/default --metrics=off \
  --severity ERROR --error --baseline-commit <BASELINE from security-code-scan.yml> --exclude .github .
```

`--baseline-commit` needs a clean working tree. Drop it to see the older findings too. Secrets are left to Gitleaks and workflows to zizmor.

## Image and chart scan (Trivy)

Trivy 0.77.0, checks for Dockerfiles, Kubernetes and Helm only: no secret scan (Gitleaks) and no lockfile scan. Download the release archive and verify it against its checksums file; do not use the action (releases compromised in March 2026).

```bash
trivy config --severity HIGH,CRITICAL --exit-code 1 --ignorefile .trivyignore.yaml \
  --skip-check-update --disable-telemetry --skip-dirs '**/node_modules' .
```

A chart that needs values is scanned on its own with `--helm-values <chart>/ci/scan-values.yaml`; add new services to that file. Trivy only warns when it cannot render a chart, so CI fails on `Skipping chart`. `.trivyignore.yaml` lists debt: remove the line when the file is fixed.

## OS packages in images

The release scans the pushed digest and warns. To check one locally:

```bash
trivy image --scanners vuln --pkg-types os --severity HIGH,CRITICAL --ignore-unfixed <image>
```

An end-of-life base has no fixes left to apply: move to a supported tag. When the base is current but lags, add `USER 0`, `RUN apk upgrade --no-cache`, then the non-root `USER` again. A package the image pins (nginx) only moves with a newer tag.

## Dependency scan (OSV-Scanner)

OSV-Scanner 2.8.1, pinned by checksum, over every committed lockfile:

```bash
osv-scanner scan source --no-resolve -L <lockfile> [-L <lockfile> ...]
```

CI fails on HIGH or CRITICAL advisories that `.osv-ignore` does not list (`<package> <advisory> <score>`). That file is debt: upgrade and remove the line. It also runs nightly, so `main` turns red when an advisory is published for a version in use.

## Workflow scan (zizmor)

```bash
pipx run --spec zizmor==1.33.1 zizmor --offline --min-severity high .github/workflows
```

A repository's `security-workflow-scan.yml` only reports while it still has High findings (`continue-on-error`). Pin actions to a commit SHA.

## 2. Review checklist for AI configuration and prompts

- **Permissions:** no bypass mode, no `Bash(*)`. An allow rule on an interpreter or package runner (`python3 *`, `pnpm exec *`, `npx *`, `make *`) allows any code: keep it as narrow as the command you need.
- **Hooks:** local, versioned scripts; no download-and-execute, no network in context-injecting hooks, a `timeout` on each.
- **MCP:** known servers only, HTTPS, pinned packages, no auto-trust of all project servers, no secret in `env`.
- **Skills, agents, plugins:** read the whole content and bundled scripts; least tools; bounded turns.
- **Prompts and instructions:** no secrets, tokens, customer data or internal hosts that are not needed (more so in a public repository); nothing telling the model to override earlier rules, no obfuscated or base64 blocks.
- **Untrusted input:** an agent that reads outside content must not also push, deploy, send or delete without approval.

## 3. Secure by design checklist (features)

Before coding, answer: what is protected, who may act, where does untrusted input enter?

- **Access:** deny by default; authenticate and authorise on the server in the use case, per resource and per tenant (no IDOR); least privilege for service accounts.
- **Input and output:** validate at driver adapters (type, size, allow-list); parameterised queries; encode output; no shell string built from input; check URLs before fetching (SSRF); bound uploads and paths.
- **Secrets and data:** secret store or environment only; TLS; encrypt sensitive data at rest; no PII or tokens in logs, URLs or analytics (rule 9, [`observability.md`](observability.md)).
- **Sessions and abuse:** secure, HttpOnly, SameSite cookies; CSRF protection; rate limits and timeouts.
- **Failures:** fail closed; no stack traces or internals to clients; audit log for security-relevant actions.
- **Supply chain:** lockfiles, pinned versions, dependency audit, minimal CI `permissions`; no self-hosted runner on public repositories.
- **LLM features:** model output is untrusted input; no model-chosen action without server-side authorisation.
- **Tests:** cover the refusals (unauthenticated, wrong tenant, oversize, malformed) in use case and feature tests.

No checklist or scanner removes every risk. Say what was checked and what was not.
