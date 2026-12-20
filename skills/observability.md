# Observability Skills

**When to use:** Logging, tracing, correlation across web, mobile and backend; debugging end-to-end flows; telemetry changes.

## End-to-end request flow (mental model)

```
Browser / mobile app
  → HTTP client → BFF (backend-for-frontend)
      → domain use cases → driven adapters (DB, external APIs)
  → Response

Parallel telemetry:
  → first-party analytics events (client → own BFF → analytics service, opt-in consent)
  → stdout JSON logs → log shipper → log store
```

**To debug a user journey:** align **time window**, **user identity** (pseudonymous id or `x-user-id`) and **path** across browser devtools, mobile logs, BFF logs and the log store.

## Correlation and identity

**Rules (mandatory):** [`rules/observability-rules.md`](../rules/observability-rules.md).

## Backend (BFF and services)

**Rules (mandatory):** [`rules/observability-rules.md`](../rules/observability-rules.md).

## Frontend web and mobile

**Rules (mandatory):** [`rules/observability-rules.md`](../rules/observability-rules.md).

## Analytics principles

Tube side (ingest, allow-list, retention, replay): `enabler-analytics-tube-skills.md` in the Kapita layer.

**Rules (mandatory):** [`rules/observability-rules.md`](../rules/observability-rules.md).

## Implementation checklist (new features)

1. Log at the **boundary** (route handler, adapter egress) with **operation** + **resource** + **duration_ms**.
2. Reuse Makefile targets; do not log bodies with tokens or PII.
3. Tracking changes: tests with **faked** tracking ports (see `testing.md`).
4. If you add an error reporter (e.g. Sentry), keep the same correlation id across spans and error reports.

Kapita wiring (middleware, tracking packages, flags, file paths): `kapita-observability.md` in the Kapita layer.
