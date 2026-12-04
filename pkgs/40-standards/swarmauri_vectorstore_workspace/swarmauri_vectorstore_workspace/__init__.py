from importlib.metadata import PackageNotFoundError, version

from .WorkspaceVectorStore import WorkspaceVectorStore

try:
    __version__ = version("swarmauri_vectorstore_workspace")
except PackageNotFoundError:
    __version__ = "0.1.0"

__all__ = ["WorkspaceVectorStore"]
