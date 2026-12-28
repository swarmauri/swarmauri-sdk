from __future__ import annotations

import hashlib
import io
from abc import abstractmethod
from typing import BinaryIO

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from typing import Literal
from pydantic import Field
from swarmauri_core.git_filters import IGitFilter


@ComponentBase.register_model()
class GitFilterBase(IGitFilter, ComponentBase):
    """Base class providing ``clean`` and ``smudge`` helpers."""

    resource: str = Field(default=ResourceTypes.GIT_FILTER.value, frozen=True)
    type: Literal["GitFilterBase"] = "GitFilterBase"

    @abstractmethod
    def upload(
        self, key: str, data: BinaryIO
    ) -> str:  # pragma: no cover - interface
        """Store *data* under *key* and return a URI or identifier."""

    @abstractmethod
    def download(self, key: str) -> BinaryIO:  # pragma: no cover - interface
        """Return a binary file-like object for *key*."""

    @classmethod
    @abstractmethod
    def from_uri(
        cls, uri: str
    ) -> GitFilterBase:  # pragma: no cover - interface
        """Create a filter instance from *uri*."""

    def clean(self, data: bytes) -> str:
        oid = "sha256:" + hashlib.sha256(data).hexdigest()
        try:
            self.download(oid)
        except (FileNotFoundError, KeyError):
            # Some storage backends may raise ``KeyError`` instead of
            # ``FileNotFoundError``
            # when an object is missing. Treat both cases as a cache miss and
            # upload.
            self.upload(oid, io.BytesIO(data))
        return oid

    def smudge(self, oid: str) -> bytes:
        with self.download(oid) as fh:
            return fh.read()
