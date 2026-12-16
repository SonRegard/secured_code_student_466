import os
import tarfile
import tempfile
import unittest
from pathlib import Path

import app
import app_fixed

MARKER = Path(tempfile.gettempdir()) / 'pwn_marker'
SEP = '&' if os.name == 'nt' else ';'
PAYLOAD = f'file.txt {SEP} echo VULN > "{MARKER}"'


class CommandInjectionTests(unittest.TestCase):
    def setUp(self):
        self.old_dir = os.getcwd()
        self.work = tempfile.TemporaryDirectory()
        os.chdir(self.work.name)
        Path('file.txt').write_text('hello', encoding='utf-8')
        MARKER.unlink(missing_ok=True)

    def tearDown(self):
        os.chdir(self.old_dir)
        self.work.cleanup()
        MARKER.unlink(missing_ok=True)

    def test_vulnerable_creates_marker(self):
        app.compress(PAYLOAD)
        self.assertTrue(MARKER.exists())

    def test_fixed_rejects_payload(self):
        with self.assertRaises(ValueError):
            app_fixed.compress(PAYLOAD)
        self.assertFalse(MARKER.exists())

    def test_fixed_creates_archive(self):
        self.assertEqual(app_fixed.compress('*.txt'), 0)
        with tarfile.open('out.tar.gz') as tar:
            self.assertEqual(tar.getnames(), ['file.txt'])


if __name__ == '__main__':
    unittest.main()
