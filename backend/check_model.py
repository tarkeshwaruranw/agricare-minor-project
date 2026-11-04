import json
from pathlib import Path

import torch
import torch.nn as nn
from torchvision import models


# Model paths
MODEL_DIR = Path("app/models")

MODEL_PATH = MODEL_DIR / "model.pth"
CLASS_PATH = MODEL_DIR / "class_indices.json"


# Load class mappings
with open(CLASS_PATH, "r") as file:
    class_indices = json.load(file)

num_classes = len(class_indices)

print("Number of classes:", num_classes)


# Create ResNet18 architecture
model = models.resnet18(weights=None)

model.fc = nn.Linear(
    model.fc.in_features,
    num_classes
)


# Load trained weights
state_dict = torch.load(
    MODEL_PATH,
    map_location="cpu",
    weights_only=True
)

model.load_state_dict(state_dict, strict=True)

model.eval()

print("\nModel loaded successfully!")
print("Architecture: ResNet18")
print("Output classes:", model.fc.out_features)
print("Device: CPU")