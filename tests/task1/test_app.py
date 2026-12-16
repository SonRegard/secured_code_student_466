import unittest

import app
import app_fixed

PAYLOAD = "' OR '1'='1' -- "


class LoginTests(unittest.TestCase):
    def setUp(self):
        app.init()

    def test_valid_login(self):
        self.assertTrue(app.login("alice", "alicepass"))
        self.assertTrue(app_fixed.login("alice", "alicepass"))

    def test_wrong_password(self):
        self.assertFalse(app_fixed.login("alice", "x"))

    def test_injection_works_on_vulnerable(self):
        self.assertTrue(app.login(PAYLOAD, "x"))

    def test_injection_fails_on_fixed(self):
        self.assertFalse(app_fixed.login(PAYLOAD, "x"))


if __name__ == "__main__":
    unittest.main()
