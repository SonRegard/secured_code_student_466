import unittest

import app
import app_fixed

PT = b'A' * 32


class CryptoTests(unittest.TestCase):
    def test_ecb_leaks_pattern(self):
        _, _, ct = app.encrypt(PT)
        self.assertEqual(ct[:16], ct[16:32])

    def test_gcm_round_trip_without_pattern(self):
        key, nonce, ct = app_fixed.encrypt(PT)
        self.assertNotEqual(ct[:16], ct[16:32])
        self.assertEqual(app_fixed.decrypt(key, nonce, ct), PT)

    def test_new_nonce_each_time(self):
        first, second = app_fixed.encrypt(PT), app_fixed.encrypt(PT)
        self.assertNotEqual(first[1], second[1])
        self.assertNotEqual(first[2], second[2])

    def test_wrong_aad_fails(self):
        key, nonce, ct = app_fixed.encrypt(PT, b'user=alice')
        with self.assertRaises(ValueError):
            app_fixed.decrypt(key, nonce, ct, b'user=bob')

    def test_tampered_ciphertext_fails(self):
        key, nonce, ct = app_fixed.encrypt(PT)
        bad = bytes([ct[0] ^ 1]) + ct[1:]
        with self.assertRaises(ValueError):
            app_fixed.decrypt(key, nonce, bad)


if __name__ == '__main__':
    unittest.main()
