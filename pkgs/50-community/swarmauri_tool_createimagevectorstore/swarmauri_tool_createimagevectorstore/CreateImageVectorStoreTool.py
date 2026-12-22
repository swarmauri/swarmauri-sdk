"""Create a queryable collection from image records and their embeddings."""

import heapq
import json
import math
from collections.abc import Sequence
from dataclasses import dataclass
from typing import (
    Literal,
    NotRequired,
    Protocol,
    Required,
    TypedDict,
    runtime_checkable,
)

from pydantic import ConfigDict, Field, PrivateAttr
from pydantic.json_schema import SkipJsonSchema
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_standard.tools.Parameter import Parameter


@runtime_checkable
class ImageEmbedder(Protocol):
    """Image adapter supplied by the application."""

    def infer_vector(self, image: object) -> object:
        """Return a vector or an SDK vector wrapper."""
        ...


class ImageRecord(TypedDict, total=False):
    """An identified image or its embedding, with optional search metadata."""

    id: Required[str]
    image: object
    embedding: Sequence[float]
    uri: str
    metadata: dict[str, object]


class ImageMatch(TypedDict):
    """A cosine similarity hit for the SDK image query tool."""

    id: str
    score: float
    metadata: dict[str, object]
    uri: NotRequired[str]


def _normalize(value: object) -> tuple[float, ...]:
    """Normalize without squaring unscaled, potentially large values."""
    if (
        not isinstance(value, Sequence)
        or isinstance(value, (str, bytes, bytearray))
        or not value
    ):
        raise ValueError("expected a nonempty numeric vector")
    if any(type(item) not in (int, float) for item in value):
        raise ValueError("expected numeric coordinates")
    try:
        vector = tuple(float(item) for item in value)
    except OverflowError as exc:
        raise ValueError("coordinate outside floating-point range") from exc
    if not all(map(math.isfinite, vector)):
        raise ValueError("coordinates must be finite")
    scale = max(map(abs, vector))
    if not scale:
        raise ValueError("a zero vector has no cosine similarity")
    scaled = tuple(item / scale for item in vector)
    length = math.hypot(*scaled)
    return tuple(item / length for item in scaled)


def _metadata(value: object) -> str:
    """Preserve the JSON representation without silently changing keys."""
    if not isinstance(value, dict):
        raise ValueError("metadata must be a JSON object")
    try:
        encoded = json.dumps(value, allow_nan=False)
        if json.loads(encoded) == value:
            return encoded
    except (TypeError, ValueError, RecursionError) as exc:
        raise ValueError("metadata must be JSON compatible") from exc
    raise ValueError("metadata must round-trip through JSON")


@dataclass(frozen=True, slots=True)
class _Entry:
    identifier: str
    vector: tuple[float, ...]
    metadata: str
    uri: str | None


@dataclass(frozen=True, slots=True)
class ImageVectorStore:
    """Read-only collection that supports exact cosine retrieval."""

    _entries: tuple[_Entry, ...]

    def retrieve_by_vector(
        self, vector: Sequence[float], top_k: int = 5
    ) -> list[ImageMatch]:
        """Return the best matches, preserving input order for equal scores.

        Args:
            vector: Nonzero embedding in the collection's feature space.
            top_k: Maximum number of results to return.
        """
        if type(top_k) is not int or top_k < 1:
            raise ValueError("top_k must be a positive integer")
        query = _normalize(vector)
        if len(query) != len(self._entries[0].vector):
            raise ValueError("query dimensions do not match the collection")
        scores = (
            (
                math.fsum(
                    a * b for a, b in zip(query, row.vector, strict=True)
                ),
                row,
            )
            for row in self._entries
        )
        hits: list[ImageMatch] = []
        for score, row in heapq.nlargest(
            top_k, scores, key=lambda pair: pair[0]
        ):
            match: ImageMatch = {
                "id": row.identifier,
                "score": min(1.0, max(-1.0, score)),
                "metadata": json.loads(row.metadata),
            }
            if row.uri is not None:
                match["uri"] = row.uri
            hits.append(match)
        return hits


@ComponentBase.register_type(ToolBase, "CreateImageVectorStoreTool")
class CreateImageVectorStoreTool(ToolBase):
    """Create an image store from a complete batch of image records."""

    model_config = ConfigDict(arbitrary_types_allowed=True)
    version: str = "0.1.0"
    name: str = "CreateImageVectorStoreTool"
    description: str = "Create a cosine similarity index for images."
    # Preserve the registered subtype and concrete parameter discriminator
    # when restoring JSON through the narrower ToolBase field definitions.
    type: Literal["CreateImageVectorStoreTool"] = "CreateImageVectorStoreTool"  # type: ignore[assignment]
    parameters: list[Parameter] = Field(  # type: ignore[assignment]
        default_factory=lambda: [
            Parameter(
                name="records",
                input_type="array",
                description="Records with an id and an image or embedding.",
                required=True,
            ),
        ]
    )
    image_embedder: SkipJsonSchema[ImageEmbedder | None] = Field(
        default=None, exclude=True
    )
    _store: ImageVectorStore | None = PrivateAttr(default=None)

    @property
    def vector_store(self) -> ImageVectorStore | None:
        """Return the latest successfully created collection, if any."""
        return self._store

    def _embed(self, image: object) -> object:
        if self.image_embedder is None:
            raise ValueError("image input requires an image_embedder")
        result = self.image_embedder.infer_vector(image)
        if isinstance(result, Sequence) and len(result) == 1:
            item = result[0]
            if hasattr(item, "value"):
                return item.value
        return getattr(result, "value", result)

    def __call__(self, records: list[ImageRecord]) -> dict[str, int]:
        """Replace the current store and return its size and vector width.

        Args:
            records: Images or embeddings identified by distinct string IDs.
        """
        if not isinstance(records, list) or not records:
            raise ValueError("records must be a nonempty list")
        entries: list[_Entry] = []
        seen: set[str] = set()
        for record in records:
            if not isinstance(record, dict):
                raise ValueError("each record must be an object")
            identifier = record.get("id")
            if not isinstance(identifier, str) or not identifier.strip():
                raise ValueError("a nonempty string id is required")
            if identifier in seen:
                raise ValueError("duplicate image id")
            seen.add(identifier)
            uri = record.get("uri")
            if uri is not None and not isinstance(uri, str):
                raise ValueError("uri must be a string")
            metadata = _metadata(record.get("metadata", {}))
            if ("image" in record) == ("embedding" in record):
                raise ValueError("provide exactly one of image or embedding")
            if "image" in record:
                if record["image"] is None:
                    raise ValueError("image cannot be null")
                vector = _normalize(self._embed(record["image"]))
            else:
                vector = _normalize(record["embedding"])
            if entries and len(vector) != len(entries[0].vector):
                raise ValueError("all embeddings must have equal dimensions")
            entries.append(_Entry(identifier, vector, metadata, uri))
        self._store = ImageVectorStore(tuple(entries))
        return {"count": len(entries), "dimensions": len(entries[0].vector)}
