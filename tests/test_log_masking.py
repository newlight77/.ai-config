import sys
import unittest
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from log_masking import kv  # noqa: E402


@dataclass
class User:
    id: int
    email: str


class LogMaskingTest(unittest.TestCase):
    def test_sensitive_keys_are_masked(self):
        for key in ("email", "password", "newPassword", "iban", "access_token", "apiKey", "home_address",
                    "phoneNumber", "first_name", "client_ip", "tokens"):
            self.assertEqual(kv(**{key: "x1"}), f"{key}=***")

    def test_other_keys_are_kept(self):
        self.assertEqual(kv(user_id=42, spinner="on", description="ok"), "user_id=42 spinner=on description=ok")

    def test_sensitive_values_are_masked_under_any_key(self):
        for value in ("a.b@example.com", "FR76 3000 6000 0112 3456 7890 189", "Bearer abc.def",
                      "eyJhbGci.eyJzdWIi.sig"):
            self.assertEqual(kv(note=value), "note=***")

    def test_nested_and_objects(self):
        self.assertEqual(kv(user=User(1, "a@b.co")), "user={id=1, email=***}")
        self.assertEqual(kv(items=[{"token": "t"}]), "items=[{token=***}]")
        self.assertEqual(kv(client=object()), "client=<object>")

    def test_error_message_and_line_breaks(self):
        self.assertEqual(kv(error_message="no a@b.co\nfake"), "error message=no ***\\nfake")


if __name__ == "__main__":
    unittest.main()
