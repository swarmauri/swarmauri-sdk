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
from swarmauri_parameter_default.Parameter import Parameter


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


_MAX_RECORDS = 10_000
_MAX_DIMENSIONS = 8_192
_MAX_COORDINATES = 4_000_000
_MAX_METADATA_BYTES = 64 * 1024
_MAX_TOTAL_METADATA_BYTES = 16 * 1024 * 1024
_MAX_ID_LENGTH = 512
_MAX_URI_LENGTH = 4_096
_MAX_TOP_K = 500


def _normalize(value: object) -> tuple[float, ...]:
    """Normalize without squaring unscaled, potentially large values."""
    if (
        not isinstance(value, Sequence)
        or isinstance(value, (str, bytes, bytearray))
        or not value
    ):
        raise ValueError("expected a nonempty numeric vector")
    if len(value) > _MAX_DIMENSIONS:
        raise ValueError("too many embedding dimensions")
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


def _metadata(value: object) -> bytes:
    """Bound compact UTF-8 JSON and reject lossy conversions."""
    if not isinstance(value, dict):
        raise ValueError("metadata must be a JSON object")
    encoder = json.JSONEncoder(
        allow_nan=False, ensure_ascii=False, separators=(",", ":")
    )
    encoded = bytearray()
    try:
        for part in encoder.iterencode(value):
            if len(part) > _MAX_METADATA_BYTES - len(encoded):
                break
            encoded.extend(part.encode("utf-8"))
            if len(encoded) > _MAX_METADATA_BYTES:
                break
        else:
            if json.loads(encoded) == value:
                return bytes(encoded)
            raise ValueError("lossy conversion")
    except (TypeError, ValueError, RecursionError) as exc:
        raise ValueError("metadata must round-trip through JSON") from exc
    raise ValueError("metadata exceeds the per-record byte limit")


def _check_width(width: int, expected: int | None, count: int) -> None:
    if expected is not None and width != expected:
        raise ValueError("all embeddings must have equal dimensions")
    if count * width > _MAX_COORDINATES:
        raise ValueError("collection exceeds the coordinate limit")


@dataclass(frozen=True, slots=True)
class _Prepared:
    identifier: str
    image: object
    vector: tuple[float, ...] | None
    metadata: bytes
    uri: str | None


@dataclass(frozen=True, slots=True)
class _Entry:
    identifier: str
    vector: tuple[float, ...]
    metadata: bytes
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
            top_k: Maximum results to return (1 to 500).
        """
        if type(top_k) is not int or not 1 <= top_k <= _MAX_TOP_K:
            raise ValueError("top_k must be an integer from 1 to 500")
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

        Validate the entire batch before calling the configured embedder.
        The first available vector determines the full coordinate budget.
        A failed call leaves the previous snapshot unchanged.

        Args:
            records: Images or embeddings identified by distinct string IDs.
        """
        if not isinstance(records, list) or not records:
            raise ValueError("records must be a nonempty list")
        count = len(records)
        if count > _MAX_RECORDS:
            raise ValueError("too many image records")
        prepared: list[_Prepared] = []
        width: int | None = None
        total_bytes = 0
        seen: set[str] = set()
        for record in records:
            if not isinstance(record, dict):
                raise ValueError("each record must be an object")
            identifier = record.get("id")
            if (
                not isinstance(identifier, str)
                or len(identifier) > _MAX_ID_LENGTH
                or not identifier.strip()
            ):
                raise ValueError(
                    "id must be a nonblank string of at most 512 characters"
                )
            if identifier in seen:
                raise ValueError("duplicate image id")
            seen.add(identifier)
            uri = record.get("uri")
            if uri is not None and (
                not isinstance(uri, str) or len(uri) > _MAX_URI_LENGTH
            ):
                raise ValueError(
                    "uri must be a string of at most 4096 characters"
                )
            metadata = _metadata(record.get("metadata", {}))
            total_bytes += len(metadata)
            if total_bytes > _MAX_TOTAL_METADATA_BYTES:
                raise ValueError("collection exceeds the metadata byte limit")
            if ("image" in record) == ("embedding" in record):
                raise ValueError("provide exactly one of image or embedding")
            supplied = None
            if "image" in record:
                if record["image"] is None:
                    raise ValueError("image cannot be null")
                if self.image_embedder is None:
                    raise ValueError("image input requires an image_embedder")
            else:
                supplied = _normalize(record["embedding"])
                _check_width(len(supplied), width, count)
                width = len(supplied)
            prepared.append(
                _Prepared(
                    identifier, record.get("image"), supplied, metadata, uri
                )
            )

        entries: list[_Entry] = []
        for row in prepared:
            vector = row.vector
            if vector is None:
                vector = _normalize(self._embed(row.image))
                _check_width(len(vector), width, count)
                width = len(vector)
            entries.append(
                _Entry(row.identifier, vector, row.metadata, row.uri)
            )
        self._store = ImageVectorStore(tuple(entries))
        return {"count": count, "dimensions": len(entries[0].vector)}
