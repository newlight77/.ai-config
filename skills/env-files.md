# Environment Files — Naming Convention

**When to use:** Creating, locating, or documenting env files for any backend service, BFF, web frontend, or seed script across all namespaces and local development.

## Pattern

```
<kind>.<component>.<namespace>.env
```

| Segment | Values | Notes |
|---------|--------|-------|
| `kind` | `bff`, `web`, `svc`, `seed` | Type of the app or script |
| `component` | e.g. `bff-backoffice`, `web-enabler`, `svc-product-tube`, `seed-kapita` | Full component name; prefix matches `kind` (`bff-*`, `web-*`, `svc-*`, `seed-*`) |
| `namespace` | a stage (`dev`, `staging`, `prod`), a tool namespace, `local`, `template` | `local` = developer machine; `template` = checked-in defaults with no secrets |

Files **end** with `.env` — the kind is the first segment, not a file extension prefix.

## Single-instance tool namespaces

A tool namespace deploys **one instance only** (no dev/staging copy). Its apps are `app-<namespace>-bff` and `app-<namespace>-web`:

```
bff.bff-<namespace>.<namespace>.env      web.web-<namespace>.<namespace>.env
bff.bff-<namespace>.template.env         web.web-<namespace>.template.env
bff.bff-<namespace>.local.env            web.web-<namespace>.local.env
```

The namespaces of a repository are listed in its own skills (Kapita: `enabler-build-site-skills.md`; Shipdeck: `shipdeck-infra-skills.md`).

## Product / multi-stage apps (backoffice, main BFF, …)

Apps released through `dev → staging → prod` carry one file per stage:

```
bff.bff-backoffice.dev.env
bff.bff-backoffice.staging.env
bff.bff-backoffice.prod.env
bff.bff-backoffice.template.env
bff.bff-backoffice.local.env

web.web-backoffice.dev.env
web.web-backoffice.staging.env
web.web-backoffice.prod.env
web.web-backoffice.template.env
web.web-backoffice.local.env
```

## Services (`svc-*`)

A service deployed into one namespace:

```
svc.svc-product-tube.build.env
svc.svc-product-tube.template.env
```

## Seeds

Seeds are namespace-scoped, not app-scoped. The component name is `seed-<namespace>`:

```
seed.seed-<namespace>.<namespace>.env    seed.seed-<namespace>.template.env
```

A product with stages carries one file per stage, plus `local` and `template`. A seed targets a single namespace.

## Rules

**Rules (mandatory):** [`rules/coding-rules.md`](../rules/coding-rules.md).
