from pathlib import Path

import app
import app_fixed

SECRET = "S3cret-Test-Pass"


def last_line(path):
    return Path(path).read_text(encoding="utf-8").splitlines()[-1]


def test_vulnerable_logs_password():
    app.process_login("alice", SECRET)
    assert SECRET in last_line(app._log_path("vuln8.log"))


def test_fixed_masks_data():
    app_fixed.process_login("alice", SECRET)
    line = last_line(app_fixed.LOG_FILE)
    assert SECRET not in line
    assert "password=***" in line
    assert "alice" not in line


def test_fixed_login_still_works():
    assert app_fixed.process_login("alice", "alicepass")
    assert not app_fixed.process_login("alice", "wrong")
