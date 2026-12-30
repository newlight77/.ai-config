"""Shared masking for log messages: kv(**values) gives 'key=value' pairs with sensitive values hidden."""
import dataclasses
import re

MASK = "***"
TRACE = 5

_WORDS = {"email", "mail", "password", "passwd", "pwd", "iban", "token", "secret", "address", "phone",
          "mobile", "ssn", "dob", "birthdate", "birthday", "cvv", "pan", "cookie", "authorization", "otp", "ip", "name"}
_JOINED = ("password", "apikey", "privatekey", "cardnumber", "firstname", "lastname", "fullname", "username",
           "birthdate", "dateofbirth", "email", "iban", "token", "secret")
_VALUES = re.compile(
    r"[\w.+-]+@[\w-]+(\.[\w-]+)+"                  # email
    r"|\b[A-Z]{2}\d{2}(?: ?[A-Z0-9]){11,30}\b"     # IBAN
    r"|\bBearer\s+\S+"
    r"|\beyJ[\w-]+\.[\w-]+\.[\w-]*"                # JWT
)


def is_sensitive(key: str) -> bool:
    words = [w.lower() for w in re.findall(r"[A-Z]+(?![a-z])|[A-Z]?[a-z]+|\d+", str(key))]
    joined = "".join(words)
    return any(w in _WORDS or w.rstrip("s") in _WORDS for w in words) or any(j in joined for j in _JOINED)


def mask(key: str, value: object) -> str:
    if is_sensitive(key):
        return MASK
    if value is None:
        return "none"
    if isinstance(value, (bool, int, float)):
        return str(value)
    if isinstance(value, str):
        # one line per log: a value must not be able to forge another line
        return _VALUES.sub(MASK, value).replace("\r", "\\r").replace("\n", "\\n")
    if dataclasses.is_dataclass(value) and not isinstance(value, type):
        value = {f.name: getattr(value, f.name) for f in dataclasses.fields(value)}
    if isinstance(value, dict):
        return "{" + ", ".join(f"{mask('', k)}={mask(k, v)}" for k, v in value.items()) + "}"
    if isinstance(value, (list, tuple, set)):
        return "[" + ", ".join(mask(key, v) for v in value) + "]"
    return f"<{type(value).__name__}>"


def kv(**values: object) -> str:
    return " ".join(f"{'error message' if k == 'error_message' else k}={mask(k, v)}" for k, v in values.items())
