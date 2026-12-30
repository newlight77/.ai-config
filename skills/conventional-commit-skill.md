# Conventional Commit Skill

**When to use:** writing a commit message or a code review comment. Format, types and comment emojis:
[`rules/dev-conventional-commit-rules.md`](../rules/dev-conventional-commit-rules.md).

## Writing a commit

1. Read the staged diff. If it holds two unrelated changes, split it into two commits.
2. Pick the type from what the change does, not from the files it touches.
3. Take the ticket id from the branch name or the task and put it in a `Refs:` footer. None: no footer. Never
   invent one.
4. Summary: imperative, short (about 72 characters for the whole line), no final period.
5. Body, when the reason is not obvious: why, then what, then risk and rollback.
6. Breaking change: `!` in the header and a `BREAKING CHANGE:` footer.

## Examples

    fix(subscription/payment)/backend: refuse a return address outside our sites

    The address came from the browser unchecked, so a payment could end on another site.

    Refs: SEC15

    feat(trading/back-testing)/backend!: require an owner on back-testing runs

    BREAKING CHANGE: runs saved without an owner are hidden. Assign an owner to keep them visible.
    Refs: SEC10

## Writing a review comment

`<emoji> <Meaning>: <what, where, and what to do>`

    🚫 Blocking: the route reads another customer's run; check the owner before loading it.
    🥜 Nitpick: "recieve" should be "receive".

One emoji per comment; use 🚫 only when the change must not merge as it is.
