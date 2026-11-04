import json
import os
from getpass import getpass
from pathlib import Path

import psycopg
from dotenv import load_dotenv
from psycopg.types.json import Jsonb

from app.services.disease_info import get_disease_info


BASE_DIR = Path(__file__).resolve().parent
CLASS_PATH = BASE_DIR / "app" / "models" / "class_indices.json"

load_dotenv(BASE_DIR / ".env")


def format_names(class_name):
    crop_raw, disease_raw = class_name.split("___", 1)

    crop = (
        crop_raw.replace("_", " ")
        .replace(",", "")
        .replace("(", "")
        .replace(")", "")
        .strip()
        .title()
    )

    disease = disease_raw.replace("_", " ").strip().title()

    return crop, disease


def get_database_connection():
    database_url = os.getenv("DATABASE_URL")

    if database_url:
        print("Connecting to hosted PostgreSQL using DATABASE_URL...")
        return psycopg.connect(database_url)

    print("DATABASE_URL not found. Using local PostgreSQL settings.")

    password = os.getenv("DB_PASSWORD")

    if not password:
        password = getpass("PostgreSQL password: ")

    connection_config = {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": int(os.getenv("DB_PORT", "5432")),
        "dbname": os.getenv("DB_NAME", "backend_db"),
        "user": os.getenv("DB_USER", "postgres"),
        "password": password,
    }

    return psycopg.connect(**connection_config)


def seed_database():
    with open(CLASS_PATH, "r", encoding="utf-8") as file:
        class_indices = json.load(file)

    with get_database_connection() as conn:
        print(f"Connected database: {conn.info.dbname}")
        print(f"Database host: {conn.info.host}")

        with conn.cursor() as cursor:
            inserted = 0

            for index in range(len(class_indices)):
                class_name = class_indices[str(index)]

                crop, disease = format_names(class_name)
                info = get_disease_info(class_name)

                cursor.execute(
                    """
                    INSERT INTO disease_guidance (
                        class_name,
                        crop,
                        disease,
                        category,
                        cause,
                        symptoms,
                        favorable_conditions,
                        prevention,
                        management,
                        pesticide_note,
                        sources
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    ON CONFLICT (class_name)
                    DO UPDATE SET
                        crop = EXCLUDED.crop,
                        disease = EXCLUDED.disease,
                        category = EXCLUDED.category,
                        cause = EXCLUDED.cause,
                        symptoms = EXCLUDED.symptoms,
                        favorable_conditions = EXCLUDED.favorable_conditions,
                        prevention = EXCLUDED.prevention,
                        management = EXCLUDED.management,
                        pesticide_note = EXCLUDED.pesticide_note,
                        sources = EXCLUDED.sources,
                        updated_at = CURRENT_TIMESTAMP;
                    """,
                    (
                        class_name,
                        crop,
                        disease,
                        info["category"],
                        info["cause"],
                        Jsonb(info["symptoms"]),
                        info["favorable_conditions"],
                        Jsonb(info["prevention"]),
                        Jsonb(info["management"]),
                        info["pesticide_note"],
                        Jsonb(info["sources"]),
                    ),
                )

                inserted += 1
                print(f"{inserted:02d}. Saved: {class_name}")

            cursor.execute("SELECT COUNT(*) FROM disease_guidance")
            total = cursor.fetchone()[0]

            cursor.execute(
                """
                SELECT category, COUNT(*)
                FROM disease_guidance
                GROUP BY category
                ORDER BY category;
                """
            )

            print("\nHosted database summary:")

            for category, count in cursor.fetchall():
                print(f"{category}: {count}")

            print(f"\nTotal records in database: {total}")


if __name__ == "__main__":
    try:
        seed_database()
    except Exception as error:
        print("\nDatabase seeding failed:", error)
        raise
