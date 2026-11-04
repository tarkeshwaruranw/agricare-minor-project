import os

from pathlib import Path
from dotenv import load_dotenv
import psycopg


# Find backend directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Load environment variables
load_dotenv(BASE_DIR / ".env")


DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", "5432")),
    "dbname": os.getenv("DB_NAME", "backend_db"),
    "user": os.getenv("DB_USER", "postgres"),
    "password": os.getenv("DB_PASSWORD"),
}


def get_connection():

    if not DB_CONFIG["password"]:
        raise RuntimeError(
            "DB_PASSWORD is missing from backend/.env"
        )

    return psycopg.connect(**DB_CONFIG)