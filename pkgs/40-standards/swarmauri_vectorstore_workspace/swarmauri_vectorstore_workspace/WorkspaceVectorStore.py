from hashlib import sha256
import json
from threading import RLock
from typing import Literal, Sequence

from pydantic import ConfigDict, Field, PrivateAttr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.documents.DocumentBase import DocumentBase
from swarmauri_base.vector_stores import (
    VectorStoreBase,
    VectorStoreRetrieveMixin,
)
from swarmauri_base.vectors.VectorBase import VectorBase
from swarmauri_core.documents.IDocument import IDocument
from swarmauri_core.vector_stores.IVectorStore import IVectorStore
from swarmauri_embedding_workspace.WorkspaceEmbedding import (
    WorkspaceChunk,
    WorkspaceEmbedding,
    WorkspaceQuery,
    workspace_path,
)


def _digest(value: str) -> str:
    return sha256(value.encode()).hexdigest()


@ComponentBase.register_type(VectorStoreBase, "WorkspaceVectorStore")
class WorkspaceVectorStore(VectorStoreBase):
    """Index workspace chunks over a backend that accepts supplied vectors."""

    model_config = ConfigDict(arbitrary_types_allowed=True)
    type: Literal["WorkspaceVectorStore"] = "WorkspaceVectorStore"
    backend: IVectorStore = Field(exclude=True, repr=False, frozen=True)
    workspace: str = Field(min_length=1, frozen=True)
    embedding: WorkspaceEmbedding = Field(
        exclude=True, repr=False, frozen=True
    )
    _lock: RLock = PrivateAttr(default_factory=RLock)

    @property
    def _manifest_id(self) -> str:
        return "workspace-" + _digest(self.workspace)

    @property
    def _schema(self) -> dict:
        return self.embedding.model_dump(
            include={
                "encoder_revision",
                "content_dimensions",
                "path_dimensions",
                "path_weight",
                "ordinal_weight",
                "content_weight",
            }
        )

    def _manifest(self) -> tuple[IDocument | None, dict[str, list[str]]]:
        document = self.backend.get_document(self._manifest_id)
        if document is None:
            return None, {}
        if document.metadata["schema"] != self._schema:
            raise ValueError(
                "workspace embedding configuration changed; rebuild the index"
            )
        return document, dict(document.metadata["files"])

    def _commit(
        self, previous: IDocument | None, files: dict[str, list[str]]
    ) -> None:
        marker = DocumentBase(
            id=self._manifest_id,
            content="Workspace index manifest",
            metadata={"schema": self._schema, "files": files},
            embedding=VectorBase(
                value=[1.0] + [0.0] * (self.embedding.dimensions - 1)
            ),
        )
        if previous is None:
            self.backend.add_document(marker)
        else:
            self.backend.update_document(marker.id, marker)

    def replace_file(
        self,
        path: str,
        revision: str,
        chunks: Sequence[WorkspaceChunk],
        *,
        previous_path: str | None = None,
    ) -> None:
        """Replace a file's chunks and optionally commit a rename."""
        path = workspace_path(path)
        old_path = (
            workspace_path(previous_path)
            if previous_path is not None
            else path
        )
        if not revision:
            raise ValueError("file revision must not be empty")
        if any(
            chunk.path != path
            or chunk.ordinal != i
            or chunk.total_chunks != len(chunks)
            for i, chunk in enumerate(chunks)
        ):
            raise ValueError(
                "chunks must cover this file in consecutive ordinal order"
            )
        with self._lock:
            previous, files = self._manifest()
            documents = []
            for chunk in chunks:
                metadata = {
                    "workspace": self.workspace,
                    "path": path,
                    "revision": revision,
                    "ordinal": chunk.ordinal,
                    "total_chunks": chunk.total_chunks,
                    "start_line": chunk.start_line,
                    "end_line": chunk.end_line,
                }
                identity = _digest(
                    json.dumps([metadata, chunk.content], sort_keys=True)
                )
                documents.append(
                    DocumentBase(
                        id=identity,
                        content=chunk.content,
                        metadata=metadata,
                        embedding=self.embedding.infer_vector(chunk),
                    )
                )
            ids = [doc.id for doc in documents]
            previous_ids = set(files.pop(old_path, [])) | set(
                files.pop(path, [])
            )
            if ids:
                files[path] = ids
            for doc in documents:
                if self.backend.get_document(doc.id) is None:
                    self.backend.add_document(doc)
            self._commit(previous, files)
            for stale_id in previous_ids.difference(ids):
                self.backend.delete_document(stale_id)

    def search(
        self,
        query: WorkspaceQuery | str,
        top_k: int = 5,
        *,
        path_scope: str | None = None,
    ) -> list[IDocument]:
        if top_k < 0:
            raise ValueError("top_k must be non-negative")
        if not top_k:
            return []
        vector = self.embedding.infer_vector(query)
        with self._lock:
            _, files = self._manifest()
            if path_scope is not None:
                scope = workspace_path(path_scope)
                files = {
                    path: ids
                    for path, ids in files.items()
                    if path == scope or path.startswith(scope + "/")
                }
            docs = [
                self.backend.get_document(identity)
                for ids in files.values()
                for identity in ids
            ]
            # Stable ranking preserves the document ID tie break.
            candidates = sorted(
                (doc for doc in docs if doc is not None),
                key=lambda doc: doc.id,
            )
            scores = [float(vector.dot(doc.embedding)) for doc in candidates]
            indices = VectorStoreRetrieveMixin.top_k_indices(
                scores, top_k, descending=True
            )
            return [candidates[i] for i in indices]

    def get_document(self, doc_id: str) -> IDocument | None:
        with self._lock:
            _, files = self._manifest()
            if any(doc_id in ids for ids in files.values()):
                return self.backend.get_document(doc_id)
            return None

    def get_all_documents(self) -> list[IDocument]:
        with self._lock:
            _, files = self._manifest()
            docs = [
                self.backend.get_document(identity)
                for ids in files.values()
                for identity in ids
            ]
            return [doc for doc in docs if doc is not None]

    def add_document(self, document: IDocument) -> None:
        self.add_documents([document])

    def add_documents(self, documents: list[IDocument]) -> None:
        if not documents:
            return
        chunks = [
            WorkspaceChunk(
                doc.metadata["path"],
                doc.metadata["ordinal"],
                doc.metadata["total_chunks"],
                doc.content,
                doc.metadata["start_line"],
                doc.metadata["end_line"],
            )
            for doc in documents
        ]
        revision = documents[0].metadata["revision"]
        if any(doc.metadata["revision"] != revision for doc in documents):
            raise ValueError("a batch must contain one complete file revision")
        self.replace_file(chunks[0].path, revision, chunks)

    def update_document(
        self, doc_id: str, updated_document: IDocument
    ) -> None:
        with self._lock:
            doc = self.get_document(doc_id)
            if doc is None:
                raise KeyError(doc_id)
            if doc.metadata["total_chunks"] != 1:
                raise ValueError(
                    "use replace_file to update a multi-chunk file"
                )
            data = updated_document.metadata
            chunk = WorkspaceChunk(
                data["path"],
                0,
                1,
                updated_document.content,
                data["start_line"],
                data["end_line"],
            )
            self.replace_file(
                chunk.path,
                data["revision"],
                [chunk],
                previous_path=doc.metadata["path"],
            )

    def delete_document(self, doc_id: str) -> None:
        with self._lock:
            doc = self.get_document(doc_id)
            if doc is None:
                return
            if doc.metadata["total_chunks"] != 1:
                raise ValueError(
                    "use replace_file to remove or rewrite a multi-chunk file"
                )
            self.replace_file(
                doc.metadata["path"], doc.metadata["revision"], []
            )

    def clear_documents(self) -> None:
        with self._lock:
            previous, files = self._manifest()
            if previous is not None:
                self._commit(previous, {})
                for ids in files.values():
                    for identity in ids:
                        self.backend.delete_document(identity)

    def document_count(self) -> int:
        with self._lock:
            _, files = self._manifest()
            return sum(len(ids) for ids in files.values())
