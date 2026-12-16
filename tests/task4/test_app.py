import pickle
import tempfile
import unittest
from pathlib import Path

import app
import app_fixed

MARKER = Path(tempfile.gettempdir()) / "pickle_pwn"


class Exploit:
    def __reduce__(self):
        # изпълнява се още при pickle.loads
        return (Path.write_text, (MARKER, "PWNED"))


class DeserializationTests(unittest.TestCase):
    def setUp(self):
        MARKER.unlink(missing_ok=True)

    tearDown = setUp

    def test_vulnerable_executes_code(self):
        app.save(Exploit())
        app.load_and_use()
        self.assertTrue(MARKER.exists())

    def test_fixed_rejects_pickle(self):
        app_fixed.DATAFILE.write_bytes(pickle.dumps(Exploit()))
        with self.assertRaises(ValueError):
            app_fixed.load_and_use()
        self.assertFalse(MARKER.exists())

    def test_fixed_round_trip(self):
        app_fixed.save({"name": "alice"})
        self.assertEqual(app_fixed.load_and_use(), {"name": "alice"})

    def test_fixed_detects_tampering(self):
        app_fixed.save({"admin": False})
        raw = app_fixed.DATAFILE.read_bytes().replace(b"false", b"true")
        app_fixed.DATAFILE.write_bytes(raw)
        with self.assertRaises(ValueError):
            app_fixed.load_and_use()


if __name__ == "__main__":
    unittest.main()
