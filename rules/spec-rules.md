# Spec Rules

**Mandatory** for every repository of the workspace. Method: `.ai-config/skills/spec-driven.md`.

## Specs and reviews

- You run steps 3 and 4 and stop at `functional-review`. Never write a review line and never set `done` yourself: reviews are signed by people.
- Only `ready` specs can be picked. A `draft` spec is not work to start: list its open questions to the owner team instead. A spec in review is waiting for a person, not for you. Never reorder a queue (the owner team sets the order).
- If a behavior is unclear, contradicts a rule, or an example is missing: **stop**, write the gap as a question on the spec (`- [ ] … — answered by <who>`), set the spec back to `draft`, and tell the person. Do not guess.
- A spec is `ready` only with Loop 1 and Loop 2 complete, a user story, no open question, and the owner team's agreement.
- IDs never change and are never reused; the global queue is generated and never edited by hand.
- Loops run in order (behavior, acceptance, inner TDD); acceptance scenarios are seen failing before code is written.
- A spec is `done` only after both reviews, with its consolidated documentation listed.
