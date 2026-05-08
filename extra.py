import cv2
import numpy as np
import time
import os


def inspect_image(image_path: str) -> dict:
    start_time = time.time()

    # --- Error Handling: File existence ---
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"File not found: {image_path}")

    # --- Load Image ---
    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Unsupported image format or corrupted file")

    # --- Convert to grayscale ---
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # --- Feature 1: Brightness ---
    brightness = np.mean(gray)

    # --- Feature 2: Edge Density ---
    edges = cv2.Canny(gray, 100, 200)
    edge_density = np.sum(edges > 0) / edges.size

    # --- Decision Logic ---
    defect_detected = False
    defect_type = "none"
    confidence = 0.5
    recommendation = "No action needed"

    if edge_density > 0.1:
        defect_detected = True
        defect_type = "surface_irregularity"
        confidence = min(edge_density * 2, 1.0)
        recommendation = "Inspect surface for roughness or damage"

    elif brightness < 50 or brightness > 200:
        defect_detected = True
        defect_type = "lighting_or_surface_issue"
        confidence = 0.7
        recommendation = "Check lighting conditions or surface quality"

    # --- Processing Time ---
    end_time = time.time()
    processing_time_ms = (end_time - start_time) * 1000

    # --- Output ---
    status = "defect_detected" if defect_detected else "no_defect"

    result = {
        "filename": os.path.basename(image_path),
        "status": status,
        "confidence": round(confidence, 2),
        "defect_type": defect_type,
        "recommendation": recommendation,
        "processing_time_ms": round(processing_time_ms, 2)
    }

    return result