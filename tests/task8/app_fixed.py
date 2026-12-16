import getpass
import logging
import tempfile
from logging.handlers import RotatingFileHandler
from pathlib import Path

# отделна папка за потребителя, достъпна само за него (на POSIX)
LOG_DIR = Path(tempfile.gettempdir()) / f"app8_{getpass.getuser()}"
LOG_DIR.mkdir(mode=0o700, exist_ok=True)
LOG_DIR.chmod(0o700)
LOG_FILE = LOG_DIR / "fixed8.log"

logger = logging.getLogger("fixed8")
if not logger.handlers:  # без дублиране
    handler = RotatingFileHandler(LOG_FILE, maxBytes=1_000_000,
                                  backupCount=3, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)
    logger.propagate = False


def mask(value):
    """PII: оставя само първия знак."""
    return value[:1] + "***"


def process_login(username, password):
    ok = username == "alice" and password == "alicepass"
    # %r екранира нов ред, за да не се подправят редове в лога
    logger.info("login attempt: username=%r password=*** success=%s",
                mask(username), ok)
    return ok
