import os
from pathlib import Path

from dotenv import load_dotenv
import psycopg

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")

DATABASE_URL = os.getenv("DATABASE_URL")

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", "5432")),
    "dbname": os.getenv("DB_NAME", "backend_db"),
    "user": os.getenv("DB_USER", "postgres"),
    "password": os.getenv("DB_PASSWORD"),
}


def get_connection():
    # Hosted PostgreSQL, such as Neon
    if DATABASE_URL:
        return psycopg.connect(DATABASE_URL)

    # Local PostgreSQL fallback
    if not DB_CONFIG["password"]:
        raise RuntimeError(
            "Set DATABASE_URL or DB_PASSWORD in the environment."
        )

    return psycopg.connect(**DB_CONFIG)
