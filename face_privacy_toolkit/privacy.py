"""Small privacy primitives for embeddings you control."""

from __future__ import annotations

import hashlib
import hmac

import numpy as np

def add_noise(embedding: np.ndarray, epsilon: float = 1.0, sensitivity: float = 1.0, seed=None):
    """Add Laplace noise scaled to ``sensitivity / epsilon``."""
    if epsilon <= 0:
        raise ValueError("epsilon must be positive")
    rng = np.random.default_rng(seed)
    scale = sensitivity / epsilon
    return np.asarray(embedding, dtype=float) + rng.laplace(0, scale, np.asarray(embedding).shape)

def pseudonymize(subject_id: str, secret: bytes) -> str:
    """Keyed hash so raw identifiers never leave your machine."""
    if not secret:
        raise ValueError("a local secret key is required")
    return hmac.new(secret, subject_id.encode(), hashlib.sha256).hexdigest()[:16]

def strip_metadata(image_path: str, output_path: str) -> None:
    """Copy an image file without EXIF headers using Pillow if available."""
    try:
        from PIL import Image
    except ImportError as exc:
        raise RuntimeError("install Pillow to strip metadata") from exc
    with Image.open(image_path) as img:
        Image.fromarray(np.asarray(img)).save(output_path)
