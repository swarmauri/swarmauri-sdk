"""Logical storage keys for generated images."""

from hashlib import sha256
from uuid import UUID


def image_batch_key(scope: str, batch_id: str) -> str:
    """Return the logical storage prefix for a scoped generation batch."""
    if not scope:
        raise ValueError("An image storage scope is required")
    if UUID(batch_id).hex != batch_id:
        raise ValueError("Invalid image batch ID")
    return f"images/{sha256(scope.encode()).hexdigest()}/{batch_id}"


def image_artifact_key(scope: str, artifact_id: str) -> str:
    """Return the logical storage prefix for an opaque image reference."""
    batch_id, separator, image_id = artifact_id.partition(".")
    if not separator or UUID(image_id).hex != image_id:
        raise ValueError("Invalid image artifact ID")
    return f"{image_batch_key(scope, batch_id)}/{image_id}"
