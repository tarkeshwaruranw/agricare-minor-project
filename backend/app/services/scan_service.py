from psycopg.rows import dict_row
from psycopg.types.json import Jsonb

from app.core.database import get_connection


def save_prediction(prediction, image_name):

    with get_connection() as conn:

        with conn.cursor(row_factory=dict_row) as cursor:

            # Retrieve disease information
            cursor.execute(
                """
                SELECT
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
                FROM disease_guidance
                WHERE class_name = %s
                """,
                (prediction["predicted_class"],)
            )

            disease_info = cursor.fetchone()

            if disease_info is None:
                raise LookupError(
                    "Disease information not found in database."
                )

            # Save scan history
            cursor.execute(
                """
                INSERT INTO plant_scans (
                    image_name,
                    predicted_class,
                    crop,
                    disease,
                    status,
                    model_score,
                    review_required,
                    review_reasons,
                    top_predictions
                )
                VALUES (
                    %s, %s, %s, %s, %s,
                    %s, %s, %s, %s
                )
                RETURNING id, created_at
                """,
                (
                    image_name,
                    prediction["predicted_class"],
                    prediction["crop"],
                    prediction["disease"],
                    prediction["status"],
                    prediction["model_score"],
                    prediction["review_required"],
                    Jsonb(prediction["review_reasons"]),
                    Jsonb(prediction["top_predictions"])
                )
            )

            scan = cursor.fetchone()

            return {
                "disease_info": disease_info,
                "scan_id": scan["id"],
                "scanned_at": scan["created_at"]
            }