import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
PAYLOAD = "%x %x %x %x"

pytestmark = pytest.mark.skipif(shutil.which("gcc") is None, reason="няма gcc")


def build_and_run(source, tmp_path, *flags):
    exe = tmp_path / "prog.exe"
    subprocess.run(["gcc", *flags, str(HERE / source), "-o", str(exe)], check=True)
    return subprocess.run([str(exe), PAYLOAD], capture_output=True,
                          text=True, errors="replace")


def test_vulnerable_interprets_format(tmp_path):
    result = build_and_run("app.c", tmp_path)
    assert result.stdout and result.stdout != PAYLOAD


def test_fixed_prints_input_only(tmp_path):
    flags = ["-Wall", "-Wformat", "-Werror=format-security", "-fstack-protector-all"]
    result = build_and_run("app_fixed.c", tmp_path, *flags)
    assert result.stdout == PAYLOAD


def test_compiler_flag_rejects_vulnerable(tmp_path):
    with pytest.raises(subprocess.CalledProcessError):
        build_and_run("app.c", tmp_path, "-Wformat", "-Werror=format-security")
