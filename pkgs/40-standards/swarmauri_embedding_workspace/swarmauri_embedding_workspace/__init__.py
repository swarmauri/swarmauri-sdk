from importlib.metadata import PackageNotFoundError, version

from .WorkspaceEmbedding import (
    WorkspaceChunk,
    WorkspaceEmbedding,
    WorkspaceQuery,
)

try:
    __version__ = version("swarmauri_embedding_workspace")
except PackageNotFoundError:
    __version__ = "0.1.0"

__all__ = ["WorkspaceChunk", "WorkspaceEmbedding", "WorkspaceQuery"]
