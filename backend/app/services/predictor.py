import json
from pathlib import Path
from app.services.gradcam import generate_gradcam_base64

import torch
import torch.nn as nn

from PIL import Image, ImageOps
from torchvision import models, transforms


# -----------------------------
# CONFIGURATION
# -----------------------------

BASE_DIR = Path(__file__).resolve().parents[1]

MODEL_PATH = BASE_DIR / "models" / "model.pth"
CLASS_PATH = BASE_DIR / "models" / "class_indices.json"

DEVICE = torch.device("cpu")

# These are initial review flags, not validated
# diagnostic confidence thresholds.
REVIEW_SCORE_THRESHOLD = 60.0
REVIEW_MARGIN_THRESHOLD = 10.0


# -----------------------------
# LOAD CLASS MAPPING
# -----------------------------

with open(CLASS_PATH, "r", encoding="utf-8") as file:
    class_indices = json.load(file)

NUM_CLASSES = len(class_indices)

CLASS_NAMES = [
    class_indices[str(i)]
    for i in range(NUM_CLASSES)
]


# -----------------------------
# IMAGE PREPROCESSING
# -----------------------------

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


# -----------------------------
# LOAD TRAINED MODEL
# -----------------------------

def load_model():

    model = models.resnet18(weights=None)

    model.fc = nn.Linear(
        model.fc.in_features,
        NUM_CLASSES
    )

    state_dict = torch.load(
        MODEL_PATH,
        map_location=DEVICE,
        weights_only=True
    )

    model.load_state_dict(state_dict, strict=True)

    model.to(DEVICE)
    model.eval()

    print("AgriCare ResNet18 loaded successfully!")

    return model


model = load_model()


# -----------------------------
# FORMAT CLASS NAME
# -----------------------------

def format_disease_name(class_name):

    crop_raw, disease_raw = class_name.split("___", 1)

    crop = (
        crop_raw
        .replace("_", " ")
        .replace(",", "")
        .title()
    )

    disease = (
        disease_raw
        .replace("_", " ")
        .strip()
        .title()
    )

    status = (
        "Healthy"
        if disease.lower() == "healthy"
        else "Possible Disease"
    )

    return {
        "crop": crop,
        "disease": disease,
        "status": status
    }


# -----------------------------
# PREDICT IMAGE
# -----------------------------

def predict_image(image: Image.Image):

    image = ImageOps.exif_transpose(image)
    image = image.convert("RGB")

    input_tensor = transform(image).unsqueeze(0).to(DEVICE)

    with torch.inference_mode():

        outputs = model(input_tensor)

        probabilities = torch.softmax(outputs, dim=1)

        scores, indices = torch.topk(
            probabilities,
            k=3,
            dim=1
        )

    top_predictions = []

    for score, index in zip(scores[0], indices[0]):

        class_name = CLASS_NAMES[index.item()]

        details = format_disease_name(class_name)

        top_predictions.append({
            "class_name": class_name,
            "crop": details["crop"],
            "disease": details["disease"],
            "status": details["status"],
            "score": round(score.item() * 100, 2)
        })

    best = top_predictions[0]
    top1_idx = indices[0][0].item()

    top_score = best["score"]

    margin = (
        top_predictions[0]["score"]
        - top_predictions[1]["score"]
    )

    review_reasons = []

    if top_score < REVIEW_SCORE_THRESHOLD:
        review_reasons.append("Low top-class model score")

    if margin < REVIEW_MARGIN_THRESHOLD:
        review_reasons.append("Close competing predictions")

    gradcam_image = generate_gradcam_base64(
        model=model,
        input_tensor=input_tensor,
        original_image=image,
        target_class_idx=top1_idx
    )

    return {
        "success": True,
        "predicted_class": best["class_name"],
        "crop": best["crop"],
        "disease": best["disease"],
        "status": best["status"],
        "model_score": top_score,
        "score_type": "softmax percentage, not calibrated diagnostic confidence",
        "review_required": len(review_reasons) > 0,
        "review_reasons": review_reasons,
        "top_predictions": top_predictions,
        "gradcam_image": gradcam_image
    }