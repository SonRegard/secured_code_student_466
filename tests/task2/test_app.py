import unittest

import app
import app_fixed

PAYLOAD = '<script>alert(1)</script>'


def get(module):
    return module.app.test_client().get('/search', query_string={'q': PAYLOAD})


class XssTests(unittest.TestCase):
    def test_vulnerable_reflects_script(self):
        self.assertIn(PAYLOAD, get(app).get_data(as_text=True))

    def test_fixed_escapes_script(self):
        body = get(app_fixed).get_data(as_text=True)
        self.assertNotIn('<script>', body)
        self.assertIn('&lt;script&gt;', body)

    def test_security_headers(self):
        headers = get(app_fixed).headers
        self.assertIn('Content-Security-Policy', headers)
        self.assertEqual(headers['X-Content-Type-Options'], 'nosniff')


if __name__ == '__main__':
    unittest.main()
