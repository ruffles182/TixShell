import sqlite3
from config.settings import settings

def get_connection():
    if settings.DB_TYPE == "sqlite":
        conn = sqlite3.connect(settings.SQLITE_PATH)
        conn.row_factory = sqlite3.Row
        return conn
    else:
        raise NotImplementedError("Solo SQLite implementado por ahora")