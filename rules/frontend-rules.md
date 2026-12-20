# Frontend Rules

**Mandatory** for every repository of the workspace (generic rule 26). Read the section of the area you change; the skill named in it says how.

## Design system

Skill: [`design-system.md`](../skills/design-system.md).

- State the project's brand values and typefaces in its design-system skill; design to them
- WCAG 2.1 AA contrast, accessible focus states
- Use the shared card components; avoid bespoke glassmorphism or card implementations
- **Interactive surface hover (web):** three mandatory rules for panels/cards and list rows (`design-system.md` § *Interactive surface hover*); implement via the shared utility stylesheet and the project's panel / opt-out / list-item classes
- Always check `core-ui` before creating new UI; reuse via props/variants and composition
- When a web `core-ui` component is added, export it from the appropriate barrel, add its CSS to `src/styles/index.css`, and add UI tests.
- When a mobile design-system/core-ui widget is added, export it through the package’s public barrel, use `AppPalette`/theme values, and add widget tests.

## Figma

Skill: [`figma-design.md`](../skills/figma-design.md).

- Load the matching Figma skill/tool guidance before writing to Figma (`figma-use`, `figma-generate-design`, `figma-generate-diagram`, `figma-design-to-code`).
- Read before write: inspect the file's existing pages, components and variables; reuse, do not duplicate.
- Build incrementally, one screen or section at a time, and verify each.
- Implementing from Figma: fetch design context for the exact node, then translate to `core-ui` components and tokens, not pixel-copied CSS (see `react-design.md`).

## Design system and placement

**Rule 7.** **Design system check**: For frontend changes, respect design system (`.ai-config/skills/design-system.md`); use `react-design.md` for component design and `figma-design.md` for design/Figma work.

**Rules 14–15. Placement and decomposition** (web and mobile; levels and containers: `architecture-rules.md` F1–F5):
- Feature objects, views and pages stay in their domain or capability context (`presentation/featured`, `components`, `pages`, …). Generic atomic UI belongs in `frontend-web/packages/core/lib/core-ui` or `frontend-mobile/packages/core/lib/core-ui`, with token-based styles and tests.
- `frontend-mobile/apps/app-mobile` only routes and composes (thin screen re-exports): `docs/architecture/1.atomic-hexagonal-architecture.md`.
- Split a large or reusable component or widget before adding behavior; extract reusable logic to hooks, helpers or use cases.
