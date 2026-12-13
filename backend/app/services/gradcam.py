import base64
from io import BytesIO

import numpy as np
from PIL import Image
import torch
import torch.nn as nn
import torch.nn.functional as F


def _get_target_layer(model: nn.Module) -> nn.Module:
    """Extracts the last convolutional block (layer4[-1]) of ResNet18."""
    if hasattr(model, "layer4"):
        return model.layer4[-1]

    last_conv = None
    for module in model.modules():
        if isinstance(module, nn.Conv2d):
            last_conv = module
    if last_conv is None:
        raise ValueError("No convolutional layer found in the model.")
    return last_conv


def generate_gradcam_base64(
    model: nn.Module,
    input_tensor: torch.Tensor,
    original_image: Image.Image,
    target_class_idx: int,
) -> str | None:
    """
    Generates a Grad-CAM heatmap for the predicted class and returns it as a base64 PNG string.
    Returns None if an error occurs so that the prediction does not crash.
    """
    activations = None
    gradients = None

    try:
        target_layer = _get_target_layer(model)

        def forward_hook(_module, _inp, output):
            nonlocal activations
            activations = output.detach()

        def backward_hook(_module, _grad_input, grad_output):
            nonlocal gradients
            gradients = grad_output[0].detach()

        fwd_handle = target_layer.register_forward_hook(forward_hook)
        bwd_handle = target_layer.register_full_backward_hook(backward_hook)

        try:
            with torch.enable_grad():
                grad_input = input_tensor.detach().clone().requires_grad_(True)
                logits = model(grad_input)
                target_score = logits[0, target_class_idx]

                model.zero_grad(set_to_none=True)
                target_score.backward()
        finally:
            fwd_handle.remove()
            bwd_handle.remove()
            model.zero_grad(set_to_none=True)

        if activations is None or gradients is None:
            return None

        weights = gradients.mean(dim=(2, 3), keepdim=True)
        cam = (weights * activations).sum(dim=1, keepdim=True)
        cam = F.relu(cam)

        orig_rgb = original_image.convert("RGB")
        orig_w, orig_h = orig_rgb.size
        cam = F.interpolate(
            cam, size=(orig_h, orig_w), mode="bilinear", align_corners=False
        )

        cam_np = cam.squeeze().cpu().numpy()
        cam_min, cam_max = float(cam_np.min()), float(cam_np.max())
        if cam_max - cam_min > 1e-8:
            cam_np = (cam_np - cam_min) / (cam_max - cam_min)
        else:
            cam_np = np.zeros_like(cam_np)

        r = np.clip(1.5 - np.abs(4.0 * cam_np - 3.0), 0.0, 1.0)
        g = np.clip(1.5 - np.abs(4.0 * cam_np - 2.0), 0.0, 1.0)
        b = np.clip(1.5 - np.abs(4.0 * cam_np - 1.0), 0.0, 1.0)
        heatmap_rgb = (np.stack([r, g, b], axis=-1) * 255).astype(np.uint8)

        heatmap_img = Image.fromarray(heatmap_rgb)
        overlay = Image.blend(orig_rgb, heatmap_img, alpha=0.45)

        buffer = BytesIO()
        overlay.save(buffer, format="PNG")
        encoded = base64.b64encode(buffer.getvalue()).decode("utf-8")
        return f"data:image/png;base64,{encoded}"

    except Exception:
        return None
