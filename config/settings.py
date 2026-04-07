import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    DB_TYPE = os.getenv("DB_TYPE", "sqlite")
    SQLITE_PATH = os.getenv("SQLITE_PATH", "tickets.db")

settings = Settings()