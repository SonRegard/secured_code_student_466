import re
from pathlib import Path

# път спрямо самия тест, а не спрямо текущата папка
REQUIREMENTS = Path(__file__).resolve().parent / "requirements.txt"


def flask_version():
    text = REQUIREMENTS.read_text(encoding="utf-8")
    match = re.search(r"^flask==(\d+(?:\.\d+)*)\s*$", text, re.M | re.I)
    assert match, "flask трябва да е пиннат с =="
    return tuple(int(part) for part in match.group(1).split("."))


def test_flask_is_pinned():
    flask_version()


def test_flask_is_not_old():
    assert flask_version() >= (3, 1, 3)
