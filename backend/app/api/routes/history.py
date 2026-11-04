import logging
import psycopg

from fastapi import APIRouter, HTTPException, Query
from psycopg.rows import dict_row

from app.core.database import get_connection


logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/scans/recent")
def get_recent_scans(
    limit: int = Query(default=5, ge=1, le=50)
):

    try:

        with get_connection() as conn:

            with conn.cursor(row_factory=dict_row) as cursor:

                cursor.execute(
                    """
                    SELECT
                        id,
                        image_name,
                        crop,
                        disease,
                        status,
                        model_score,
                        review_required,
                        created_at
                    FROM plant_scans
                    ORDER BY created_at DESC
                    LIMIT %s
                    """,
                    (limit,)
                )

                scans = cursor.fetchall()

                return {
                    "success": True,
                    "count": len(scans),
                    "scans": scans
                }

    except psycopg.Error:

        logger.exception("Unable to retrieve scan history")

        raise HTTPException(
            status_code=503,
            detail="Unable to retrieve scan history."
        )