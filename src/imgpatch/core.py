"""Pure image processing logic — no UI dependencies."""

from __future__ import annotations

import cv2
import numpy as np


def load_image(path: str) -> np.ndarray | None:
    """Load an image from disk. Returns BGR ndarray or None on failure."""
    img = cv2.imread(path)
    return img if img is not None else None


def save_image(img: np.ndarray, path: str) -> bool:
    """Save a BGR ndarray to disk. Returns True on success."""
    return cv2.imwrite(path, img)


def compose(
    source: np.ndarray,
    target: np.ndarray,
    x1: int,
    y1: int,
    x2: int,
    y2: int,
) -> np.ndarray:
    """Copy the rectangular region (x1,y1)-(x2,y2) from source onto target at the same position.

    Coordinates are clamped to valid bounds on both images.
    Returns a new image (copy of target with the patch applied).
    """
    if x2 <= x1 or y2 <= y1:
        raise ValueError(f"Invalid selection: ({x1},{y1})-({x2},{y2})")

    result = target.copy()
    th, tw = result.shape[:2]
    sh, sw = source.shape[:2]

    # clamp selection to both source and target bounds
    rx1 = max(0, x1)
    ry1 = max(0, y1)
    rx2 = min(x2, tw, sw)
    ry2 = min(y2, th, sh)

    if rx2 > rx1 and ry2 > ry1:
        result[ry1:ry2, rx1:rx2] = source[ry1:ry2, rx1:rx2]

    return result
