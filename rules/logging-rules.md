# Logging Rules

**Mandatory** for every repository of the workspace. **Rule 29.** **Logging convention**: new or changed code logs as
below. How-to: `.ai-config/skills/logging-skill.md`. Propagation, JSON fields and privacy: `observability-rules.md`.

## Format

    [ClassName.method][entry] <intention> - <key=value ...>
    [ClassName.method][exit] <intention> - <key=value ...> -> <key=value ... | error message=...>

- `ClassName.method`: where the code runs. A function without a class uses its module name.
- `entry` / `exit`: entry or exit of the method. A log between them has no second tag:
  `[ClassName.method] <intention> - <key=value ...>`
- Arguments: every argument, as `key=value`. A method without arguments keeps the `-` with nothing after it.
- Return: the returned value as `key=value` (`result=...` when it has no name, `result=none` when there is none).

## Mandatory

1. Log the entry of each method.
2. Log every exit of each method: each return and each error path.
3. In complex methods, add logs between entry and exit where they help (branches, loops' totals, external calls).
4. Mask sensitive values in arguments, return values and error messages: PII, email, password, IBAN, token,
   secret, address, phone number, names, birth date, card numbers, cookies, authorization headers.
5. Mask through the project's shared masking utility. If there is none, create one (see `logging-skill.md`); never
   mask by hand at a call site.

## Levels

| Event | Level |
|---|---|
| Method entry | TRACE |
| Method exit | INFO |
| Algorithm behaviour | DEBUG |
| Internal flow | INFO |
| Configuration loaded | INFO |
| API timeout or retry | WARN |
| Failed database write | ERROR |
| Failure that cannot be recovered from | FATAL |

An exit on failure takes the level of the failure (WARN, ERROR or FATAL), not INFO.

## Project rules

This sets the text of the message. Keep the project's logger, structured fields (correlation id and so on) and any
stricter privacy rule: where a project forbids a value in logs, leave it out instead of masking it.
The convention is the `message` of the JSON envelope. Lines that are read by name (`backend_api_request`, the event
names a Rust port keeps from V1) stay as they are.
