import logging
import sqlite3
from contextlib import closing

from app import DB, init


def login(username, password):
    sql = "SELECT id FROM users WHERE username=? AND password=?"
    try:
        # read-only връзка: ограничени права при логин
        with closing(sqlite3.connect(f"file:{DB}?mode=ro", uri=True)) as c:
            return c.execute(sql, (username, password)).fetchone() is not None
    except sqlite3.Error as e:
        logging.error("Грешка при вход: %s", type(e).__name__)
        return False
