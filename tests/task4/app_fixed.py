import hashlib
import hmac
import json
import os
import secrets
import tempfile
from pathlib import Path

DATAFILE = Path(tempfile.gettempdir()) / "safe_data.json"
# ключът не се пише в кода; без APP_HMAC_KEY важи само за текущия процес
KEY = os.environ.get("APP_HMAC_KEY", "").encode() or secrets.token_bytes(32)


def _sign(data):
    return hmac.new(KEY, data, hashlib.sha256).hexdigest().encode()


def save(obj):
    data = json.dumps(obj).encode()
    DATAFILE.write_bytes(_sign(data) + b"\n" + data)


def load_and_use():
    mac, _, data = DATAFILE.read_bytes().partition(b"\n")
    if not hmac.compare_digest(mac, _sign(data)):
        raise ValueError("Невалиден подпис")
    return json.loads(data)  # само данни, без run() и без код
