import numpy as np
import cv2

# Placeholder CLIP-style location model hook
def guess_location(image_path):
    img = cv2.imread(image_path)
    # stub: match features to global satellite dataset
    return {
        "candidates": [
            {"lat": 37.7749, "lon": -122.4194, "confidence": 0.42},
            {"lat": 48.8566, "lon": 2.3522, "confidence": 0.33},
        ]
    }
