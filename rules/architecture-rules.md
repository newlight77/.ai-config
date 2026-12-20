# Architecture Rules

**Mandatory** for every repository of the workspace (generic rule 25). A repository adds its own in
`kapita/.ai-config/rules/kapita-architecture-rules.md` or `shipdeck/.ai-config/rules/shipdeck-architecture-rules.md`;
on a conflict the repository's rule wins. Method and layouts: `.ai-config/skills/architecture.md`.
Each repository's structure: its `docs/architecture/` (atomic hexagonal architecture and decisions).

## Cuts and ownership

- **A1. Domains, contexts, hexagons.** A domain is a business area; a bounded context is one model with one
  vocabulary; a context holds one or more hexagons. Two contexts that share a word translate at their edge.
- **A2. A context owns its data.** No other context reads or writes its tables or imports its persistence models;
  it asks through a port, filled by the owner's API, feed or in-process use case.
- **A3. A service owns its database.** Callers from another domain or capability use the service's API. An
  in-process adapter is only for contexts of the same domain composed in the owning process. (ADR 0033: Shipdeck
  `docs/architecture/decisions/`, Kapita `docs/archive/kapita-v1/decisions/`.)
- **A4. No cross-context import of a domain core.**

## Backend: hexagonal

- **B1. Dependencies point inward.** `domain/` (`core`, `ports`, `use_cases`) imports nothing from `driver/` or
  `driven/`, and no framework, database or network library, including inside a function.
- **B2. Every effect goes through a port.** The domain makes no network, file or database call of its own.
  Adapters (`driven/`) implement ports; ports are designed before adapters.
- **B3. Use cases name what the context does** and take their ports when constructed, so a test passes fakes.
- **B4. Drivers translate.** A driver turns the wire format (JSON, CSV, file layouts, query strings, streaming)
  into domain types and domain errors into statuses. The domain never sees a request model.
- **B5. Apps compose, contexts decide.** Only composition roots wire ports to adapters. An app mounts routers,
  decides who may call them, and holds no business rule. For a router that several apps mount, the context may
  offer one `configurator` module outside its hexagons: a composition root they all call.

## Frontend: atomic hexagonal

- **F1. Same cut as the backend.** A context's web code belongs to that context; its domain logic is plain code
  that imports no UI library and is tested without a browser.
- **F2. Levels:** atoms → molecules → organisms → templates → pages. A level may use its own and lower levels,
  never a higher one.
- **F3. Only the container level (pages, or a context's featured views) calls the backend** and holds data
  fetching. Lower levels get data and callbacks as inputs.
- **F4. The design-system package is generic:** token-styled UI with no domain vocabulary, API call or use case.
  Feature components stay in the owning context or app.
- **F5. Split before adding:** a large page or component is split into components, hooks or helpers first.

## Enforcement

A rule that a script can check is checked by the repository's architecture target, and a change to a rule
updates its check. Known differences between a rule and the code are listed in the repository's file, not left
implicit.
