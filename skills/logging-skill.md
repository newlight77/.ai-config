# Logging Skill

**When to use:** writing, reviewing or debugging logging.

The convention and the levels are in [`rules/logging-rules.md`](../rules/logging-rules.md); this is how to apply it.

## Steps

1. Find the project's logger and masking utility and use them. No masking utility: copy
   [`scripts/log_masking.py`](../scripts/log_masking.py) (tests: `tests/test_log_masking.py`) into the project's shared library, or port it, with its tests.
2. Entry log first in the method, TRACE.
3. One exit log per return and per error path, after masking.
4. Add DEBUG logs for algorithm decisions and INFO logs for steps of the flow.

## Example (Python)

```python
def register(self, email: str, password: str) -> User:
    where = "[UserService.register]"
    args = kv(email=email, password=password)
    log.log(TRACE, "%s[entry] register a user - %s", where, args)
    try:
        user = self._repository.save(email, password)
    except DatabaseError as error:
        log.error("%s[exit] register a user - %s -> %s", where, args, kv(error_message=str(error)))
        raise
    log.info("%s[exit] register a user - %s -> %s", where, args, kv(user_id=user.id))
    return user
```

    [UserService.register][exit] register a user - email=*** password=*** -> user_id=42

Name the error field `error_message`; it prints as `error message=...`.

## Levels per language

| Level | Python | Java | TypeScript (pino) | Rust (tracing) |
|---|---|---|---|---|
| TRACE | custom level 5 | `trace` | `trace` | `trace!` |
| FATAL | `critical` | `error` with a `FATAL` marker | `fatal` | `error!` with `fatal = true` |

## Care

- Masking works on key names and on recognisable values (email, IBAN, bearer and JWT tokens). Free text can still
  hold a name or an address: do not log free text from users.
- An object the utility does not know prints as its type name. Pass the fields you need.
- In loops and hot paths, check the level is enabled before building the arguments.
