import json
import torch
import torch.nn as nn

from pathlib import Path
from PIL import Image, ImageOps

from torchvision import models, transforms


# -----------------------------
# FILE PATHS
# -----------------------------

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "app/models/model.pth"
CLASS_PATH = BASE_DIR / "app/models/class_indices.json"
IMAGE_PATH = BASE_DIR / "test_images/tomato_leaf.jpg"


# -----------------------------
# LOAD CLASS NAMES
# -----------------------------

with open(CLASS_PATH, "r") as file:
    class_indices = json.load(file)

class_names = [
    class_indices[str(i)]
    for i in range(len(class_indices))
]


# -----------------------------
# CREATE RESNET18
# -----------------------------

model = models.resnet18(weights=None)

model.fc = nn.Linear(
    model.fc.in_features,
    len(class_names)
)

state_dict = torch.load(
    MODEL_PATH,
    map_location="cpu",
    weights_only=True
)

model.load_state_dict(state_dict, strict=True)

model.eval()


# -----------------------------
# IMAGE TRANSFORMATION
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
# LOAD IMAGE
# -----------------------------

if not IMAGE_PATH.exists():
    raise FileNotFoundError(
        f"Image not found: {IMAGE_PATH}"
    )

image = Image.open(IMAGE_PATH)
image = ImageOps.exif_transpose(image).convert("RGB")

input_tensor = transform(image).unsqueeze(0)


# -----------------------------
# MAKE PREDICTION
# -----------------------------

with torch.inference_mode():

    outputs = model(input_tensor)

    probabilities = torch.softmax(outputs, dim=1)

    scores, indices = torch.topk(
        probabilities,
        k=3,
        dim=1
    )


# -----------------------------
# DISPLAY RESULTS
# -----------------------------

print("\n========== AGRICARE ML RESULT ==========\n")

for rank in range(3):

    index = indices[0][rank].item()

    confidence = scores[0][rank].item() * 100

    print(f"Rank: {rank + 1}")
    print(f"Prediction: {class_names[index]}")
    print(f"Model score: {confidence:.2f}%")
    print("----------------------------------------")

print("\n========== TEST COMPLETED ==============\n")