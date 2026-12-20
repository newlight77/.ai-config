# React Design Skill

**When to use:** Designing or implementing React components and pages in `frontend-web` — structure, props/variants, composition, accessibility, stories. Complements `web.md` (tooling, lint) and `design-system.md` (tokens, styling, placement).

## Component design

**Rules (mandatory):** [`rules/frontend-rules.md`](../rules/frontend-rules.md).

## Accessibility

**Rules (mandatory):** [`rules/frontend-rules.md`](../rules/frontend-rules.md).

## Stories and tests

- Every new `core-ui` component: export from the barrel, import its CSS in `src/styles/index.css`, add a Storybook story (variants + states) and UI tests.
- Stories feed the living design system (the stories app).

## From Figma to React

1. Identify the Figma node and its mapped `core-ui` component (Code Connect).
2. Map variants → props, variables → tokens; flag gaps back to the design instead of hardcoding.
3. Build with existing components; add a new generic component only when none fits.

See `figma-design.md` for the design workflow and MCP usage.
