from dataclasses import dataclass
from hashlib import blake2b
from math import exp, hypot, isfinite, sqrt
from pathlib import PureWindowsPath
from typing import Callable, Literal, Sequence

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.embeddings.EmbeddingBase import EmbeddingBase
from swarmauri_base.vectors.VectorBase import VectorBase
from swarmauri_core.vectors.IVector import IVector


def workspace_path(path: str) -> str:
    """Validate a canonical repository-relative path, preserving case."""
    normalized = path.replace(chr(92), "/")
    parts = normalized.split("/")
    if PureWindowsPath(path).drive or any(
        part in {"", ".", ".."} for part in parts
    ):
        raise ValueError(
            "path must contain canonical workspace-relative components"
        )
    return normalized


@dataclass(frozen=True)
class WorkspaceChunk:
    path: str
    ordinal: int
    total_chunks: int
    content: str
    start_line: int
    end_line: int

    def __post_init__(self) -> None:
        object.__setattr__(self, "path", workspace_path(self.path))
        if not 0 <= self.ordinal < self.total_chunks:
            raise ValueError("chunk ordinal must be within the file")
        if not 1 <= self.start_line <= self.end_line:
            raise ValueError("source lines must be one-based and ordered")


@dataclass(frozen=True)
class WorkspaceQuery:
    content: str | None = None
    path: str | None = None
    ordinal: int | None = None
    relative_position: float | None = None

    def __post_init__(self) -> None:
        if self.path is not None:
            object.__setattr__(self, "path", workspace_path(self.path))
        if self.ordinal is not None and self.ordinal < 0:
            raise ValueError("chunk ordinal must be non-negative")
        if (
            self.relative_position is not None
            and not 0 <= self.relative_position <= 1
        ):
            raise ValueError("relative position must be between zero and one")
        if (
            not self.content
            and self.path is None
            and self.ordinal is None
            and self.relative_position is None
        ):
            raise ValueError("provide at least one query signal")


def _normalize(values: list[float]) -> list[float]:
    norm = hypot(*values)
    if not isfinite(norm) or norm == 0:
        raise ValueError("embedding block must have a finite, positive norm")
    return [value / norm for value in values]


def _ordinal_channel(position: float | None) -> list[float]:
    if position is None:
        return [0.0] * 9
    return _normalize(
        [exp(-32 * (position - index / 8) ** 2) for index in range(9)]
    )


@ComponentBase.register_type(EmbeddingBase, "WorkspaceEmbedding")
class WorkspaceEmbedding(EmbeddingBase):
    """Concatenate path hierarchy, ordinal, and content vectors."""

    type: Literal["WorkspaceEmbedding"] = "WorkspaceEmbedding"
    content_encoder: Callable[[str], IVector] = Field(
        exclude=True, repr=False, frozen=True
    )
    content_dimensions: int = Field(gt=0, frozen=True)
    path_dimensions: int = Field(default=128, ge=8, frozen=True)
    path_weight: float = Field(
        default=1, gt=0, allow_inf_nan=False, frozen=True
    )
    ordinal_weight: float = Field(
        default=1, gt=0, allow_inf_nan=False, frozen=True
    )
    content_weight: float = Field(
        default=1, gt=0, allow_inf_nan=False, frozen=True
    )
    encoder_revision: str = Field(min_length=1, frozen=True)

    @property
    def dimensions(self) -> int:
        return self.path_dimensions + 18 + self.content_dimensions

    def _path(self, path: str | None) -> list[float]:
        block = [0.0] * self.path_dimensions
        if path is None:
            return block
        parts = path.split("/")
        for depth in range(1, len(parts) + 1):
            prefix = "/".join(parts[:depth])
            code = int.from_bytes(
                blake2b(prefix.encode(), digest_size=8).digest(), "big"
            )
            block[code % len(block)] += 1
        return _normalize(block)

    def _content(self, text: str | None) -> list[float]:
        if not text:
            return [0.0] * self.content_dimensions
        vector = self.content_encoder(text)
        values = list(vector.value)
        if len(values) != self.content_dimensions:
            raise ValueError("content encoder returned an unexpected width")
        return _normalize(values)

    def infer_vector(
        self, data: WorkspaceChunk | WorkspaceQuery | str, *args, **kwargs
    ) -> IVector:
        if isinstance(data, str):
            data = WorkspaceQuery(content=data)
        if isinstance(data, WorkspaceChunk):
            position = (
                data.ordinal / (data.total_chunks - 1)
                if data.total_chunks > 1
                else 0.0
            )
        else:
            position = data.relative_position
        ordinal = data.ordinal
        absolute = ordinal / (ordinal + 8) if ordinal is not None else None
        ordinal_block = _ordinal_channel(absolute) + _ordinal_channel(position)
        # Fixed scaling keeps query masks and indexed vector blocks compatible.
        blocks = (
            (self._path(data.path), self.path_weight),
            (ordinal_block, self.ordinal_weight / 2),
            (self._content(data.content), self.content_weight),
        )
        return VectorBase(
            value=[
                value * sqrt(weight)
                for block, weight in blocks
                for value in block
            ]
        )

    def fit(self, data: object) -> None:
        """The configured content encoder supplies all learned parameters."""

    def transform(
        self, data: Sequence[WorkspaceChunk | WorkspaceQuery | str] | str
    ) -> list[IVector]:
        items = [data] if isinstance(data, str) else data
        return [self.infer_vector(item) for item in items]

    def fit_transform(
        self, data: Sequence[WorkspaceChunk | WorkspaceQuery | str] | str
    ) -> list[IVector]:
        return self.transform(data)

    def extract_features(self) -> list[str]:
        return ["path", "ordinal", "content"]

    def save_model(self, path: str) -> None:
        raise NotImplementedError(
            "Persist the injected content encoder in the application"
        )

    def load_model(self, path: str) -> None:
        raise NotImplementedError(
            "Load the content encoder and inject it at construction"
        )
