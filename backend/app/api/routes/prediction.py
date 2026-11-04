from io import BytesIO


from fastapi import APIRouter, UploadFile, File, HTTPException
from PIL import Image, ImageOps, UnidentifiedImageError

from app.services.predictor import predict_image

import logging
import psycopg

from app.services.scan_service import save_prediction

logger = logging.getLogger(__name__)


router = APIRouter()

MAX_FILE_SIZE = 8 * 1024 * 1024

ALLOWED_FORMATS = {"JPEG", "PNG", "WEBP"}


@router.post("/predict")
async def predict_plant_disease(
    file: UploadFile = File(...)
):

    contents = await file.read(MAX_FILE_SIZE + 1)

    if not contents:
        raise HTTPException(
            status_code=400,
            detail="Please upload an image."
        )

    if len(contents) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="Image must be smaller than 8 MB."
        )

    try:

        with Image.open(BytesIO(contents)) as img:

            if img.format not in ALLOWED_FORMATS:
                raise HTTPException(
                    status_code=400,
                    detail="Only JPEG, PNG and WEBP images are supported."
                )

            img.verify()

        with Image.open(BytesIO(contents)) as img:

            image = ImageOps.exif_transpose(img).convert("RGB")


        result = predict_image(image)

        try:

            database_result = save_prediction(
                result,
                file.filename or "uploaded_image"
            )

        except LookupError as error:

            raise HTTPException(
                status_code=500,
                detail=str(error)
            )

        except psycopg.Error:

            logger.exception(
                "Failed to retrieve disease guidance or save scan."
            )

            raise HTTPException(
                status_code=503,
                detail="Database unavailable. Please try again."
            )

        result["disease_info"] = database_result["disease_info"]

        result["scan_id"] = database_result["scan_id"]

        result["scanned_at"] = database_result["scanned_at"]

        return result

    except HTTPException:
        raise

    except (
        UnidentifiedImageError,
        OSError,
        ValueError
    ):
        raise HTTPException(
            status_code=400,
            detail="Could not process this image."
        )