from app.core.database import get_connection


try:

    with get_connection() as conn:

        with conn.cursor() as cursor:

            cursor.execute(
                "SELECT COUNT(*) FROM disease_guidance"
            )

            total = cursor.fetchone()[0]

            print("Database connected successfully!")
            print("Disease records:", total)

            cursor.execute(
                "SELECT COUNT(*) FROM plant_scans"
            )

            scans = cursor.fetchone()[0]

            print("Previous scans:", scans)

except Exception as error:

    print("Database connection failed:", error)
    raise