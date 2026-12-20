# Frontend Rules

**Mandatory** for every repository of the workspace (generic rule 26). Read the section of the area you change; the skill named in it says how.

## Design system

Skill: [`design-system.md`](../skills/design-system.md).

- State the project's brand values and typefaces in its design-system skill; design to them
- WCAG 2.1 AA contrast, accessible focus states
- Use the shared card components; avoid bespoke glassmorphism or card implementations
- **Interactive surface hover (web):** three mandatory rules for panels/cards and list rows (see *Interactive surface hover* below); implement via the shared utility stylesheet and the project's panel / opt-out / list-item classes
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

## Styling

- One `className` per HTML element; dedicated CSS file per component
- One CSS file per page; class names `<project>-*-page__*`; no shared CSS across pages
- Generic components: own classNames; featured components override via their CSS file—not multiple classNames in TSX
- Never hardcode colors, spacing, or typography; use design tokens
  - Web: Tailwind utilities backed by CSS variables (`bg-background`, `text-text-secondary`)
  - Mobile: `AppPalette.*` and theme values

## Generic and feature UI

- Platform design-system/core-ui packages are for generic, reusable, token-driven atomic components/widgets only.
- When extracting from a page/screen, first decide whether the result is generic UI (platform design-system/core-ui) or context-specific presentation (`presentation/components` / `presentation/featured`).
- Avoid adding API calls, use-case orchestration, routing decisions, providers, or domain vocabulary to generic UI packages; pass behavior through props/callbacks.

## Interactive surface hover (web)

1. **Outermost panel/card:** primary-colour border + slight lift on hover.
2. **Nested panel/card:** no border highlight or lift on hover.
3. **List item in a panel/card:** subtle transparent background only (`color-mix(in srgb, var(--text-primary) 5%, transparent)`); no border or lift.
- Implement once in a shared utility stylesheet of `core-ui` (`styles/utilities/interactive-surface.css`); consumers opt in with the project's panel class, opt out on nested surfaces, and use a registered row class for list items
- Do not add page-local `:hover` border/lift on panel shells or list rows

## React components

- **Props API**: small, typed, intention-revealing. Prefer `variant` / `size` unions over boolean flags; pass behavior as callbacks; no API calls, routing or domain vocabulary in generic components.
- **Composition**: use `children` and slots over configuration objects; keep components presentational, put data fetching in hooks/containers.
- **State**: keep it local and minimal; derive instead of syncing; lift only when shared.

## Accessibility

- Semantic elements first (`button`, `nav`, headings in order); ARIA only to fill gaps.
- Visible focus, keyboard operability, labels for icon-only controls, WCAG 2.1 AA contrast.

## Flutter

- Prefer `StatelessWidget` / `ConsumerWidget`; push state to `ConsumerStatefulWidget` or notifiers only when needed.
- Extract repeated subtrees as top-level widgets with `const` constructors; generic → `core-ui`, domain → context `presentation/`.
- Keep `CustomPainter` and overlays in `feature/`; parents handle layout and `RepaintBoundary`.
- Split huge `State` classes with mixins or `part` files only when navigation improves; prefer small collaborators under `presentation/`.
- Required constructor args and `@immutable` widgets over deep `Map` payloads.
