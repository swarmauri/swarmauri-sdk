import json
import os
import re
from typing import Any, Dict, List, Literal, Optional

import duckdb
from pydantic import Field, PrivateAttr, field_validator

from swarmauri_vector_default import Vector
from swarmauri_document_default import Document
from swarmauri_similarity_cosine import CosineSimilarity

from swarmauri_base.vector_stores.VectorStoreBase import (
    VectorStoreBase,
    document_keywords,
)
from swarmauri_base.vector_stores.VectorStoreRetrieveMixin import (
    VectorStoreRetrieveMixin,
)
from swarmauri_base.vector_stores.VectorStoreSaveLoadMixin import (
    VectorStoreSaveLoadMixin,
)
from swarmauri_base.ComponentBase import ComponentBase


_TABLE_NAME_PATTERN = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")


@ComponentBase.register_type(VectorStoreBase, "DuckDBVectorStore")
class DuckDBVectorStore(
    VectorStoreSaveLoadMixin, VectorStoreRetrieveMixin, VectorStoreBase
):
    """A vector store implementation using DuckDB as the backend."""

    type: Literal["DuckDBVectorStore"] = "DuckDBVectorStore"
    database_name: str = Field(
        default=":memory:", description="Name of the DuckDB database"
    )
    table_name: str = Field(
        default="documents", description="Name of the table to store documents"
    )
    embed_dim: Optional[int] = Field(
        default=None, description="Dimension of the embedding vectors"
    )
    persist_dir: str = Field(
        default="./storage", description="Directory to persist the database"
    )

    _conn: Any = PrivateAttr(default=None)
    _is_initialized: bool = PrivateAttr(default=False)
    _database_path: Optional[str] = PrivateAttr(default=None)

    _similarity: CosineSimilarity = PrivateAttr(
        default_factory=CosineSimilarity
    )

    @field_validator("table_name")
    @classmethod
    def _validate_table_name(cls, table_name: str) -> str:
        if _TABLE_NAME_PATTERN.fullmatch(table_name) is None:
            raise ValueError(
                "table_name must start with an ASCII letter or underscore "
                "and contain only ASCII letters, digits, or underscores"
            )
        return table_name

    @property
    def _table_identifier(self) -> str:
        escaped_table_name = self.table_name.replace('"', '""')
        return f'"{escaped_table_name}"'

    def __init__(self, *, embedder=None, **data):
        super().__init__(**data)
        if embedder is None:
            from swarmauri_embedding_doc2vec.Doc2VecEmbedding import (
                Doc2VecEmbedding,
            )

            embedder = Doc2VecEmbedding()
        self._embedder = embedder

        if not os.path.exists(self.persist_dir):
            os.makedirs(self.persist_dir)

        if self.database_name == ":memory:":
            self._conn = duckdb.connect(self.database_name)
            self._setup_extensions(self._conn)
            self._initialize_table(self._conn)
        else:
            self._database_path = os.path.join(
                self.persist_dir, self.database_name
            )
            with duckdb.connect(self._database_path) as conn:
                self._setup_extensions(conn)
                self._initialize_table(conn)

    @staticmethod
    def _setup_extensions(conn):
        conn.install_extension("json")
        conn.load_extension("json")
        conn.install_extension("fts")
        conn.load_extension("fts")

    def connect(self) -> None:
        """Connect to the DuckDB database and initialize if necessary."""
        if not self._is_initialized:
            if self.database_name == ":memory:":
                self._initialize_table(self._conn)
            else:
                with duckdb.connect(self._database_path) as conn:
                    self._setup_extensions(conn)
                    self._initialize_table(conn)
            self._is_initialized = True

    def _initialize_table(self, conn) -> None:
        embed_dim_str = f"[{self.embed_dim}]" if self.embed_dim else "[]"
        conn.execute(
            f"""
            CREATE TABLE IF NOT EXISTS {self._table_identifier} (
                id VARCHAR PRIMARY KEY,
                content TEXT,
                embedding FLOAT{embed_dim_str},
                metadata JSON
            )"""
        )

    def disconnect(self) -> None:
        """Disconnect from the DuckDB database."""
        if self._conn and self.database_name == ":memory:":
            self._conn.close()
            self._conn = None
        self._is_initialized = False

    def _prepare_document(self, document: Document) -> Dict[str, Any]:
        if not document.embedding:
            self._embedder.fit([document.content])
            embedding = (
                self._embedder.transform([document.content])[0]
                .to_numpy()
                .tolist()
            )
        else:
            embedding = (
                document.embedding.value
                if isinstance(document.embedding, Vector)
                else document.embedding
            )

        return {
            "id": document.id,
            "content": document.content,
            "embedding": embedding,
            "metadata": json.dumps(document.metadata or {}),
        }

    def add_document(self, document: Document) -> None:
        # Ensure the document is properly prepared before insertion
        data = self._prepare_document(document)
        query = f"""
            INSERT OR REPLACE INTO {self._table_identifier}
                (id, content, embedding, metadata)
            VALUES (?, ?, ?, ?)
        """
        if self.database_name == ":memory:":
            self._conn.execute(
                query,
                [
                    data["id"],
                    data["content"],
                    data["embedding"],
                    data["metadata"],
                ],
            )
        else:
            with duckdb.connect(self._database_path) as conn:
                conn.execute(
                    query,
                    [
                        data["id"],
                        data["content"],
                        data["embedding"],
                        data["metadata"],
                    ],
                )

    def add_documents(self, documents: List[Document]) -> None:
        ids = [doc.id for doc in documents]
        contents = [doc.content for doc in documents]

        self._embedder.fit(contents)  # Fit the embedder once with all contents

        embeddings = [
            self._embedder.transform([doc.content])[0].to_numpy().tolist()
            for doc in documents
        ]
        metadatas = [json.dumps(doc.metadata or {}) for doc in documents]

        data_list = list(zip(ids, contents, embeddings, metadatas))

        query = f"""
            INSERT OR REPLACE INTO {self._table_identifier}
                (id, content, embedding, metadata)
            VALUES (?, ?, ?, ?)
        """

        if self.database_name == ":memory:":
            self._conn.executemany(query, data_list)
        else:
            with duckdb.connect(self._database_path) as conn:
                conn.executemany(query, data_list)

    @document_keywords
    def get_document(self, doc_id: str) -> Optional[Document]:
        query = (
            f"SELECT id, content, metadata FROM {self._table_identifier} "
            "WHERE id = ?"
        )
        if self.database_name == ":memory:":
            result = self._conn.execute(query, [doc_id]).fetchone()
        else:
            with duckdb.connect(self._database_path) as conn:
                result = conn.execute(query, [doc_id]).fetchone()

        if result:
            return Document(
                id=result[0], content=result[1], metadata=json.loads(result[2])
            )
        return None

    def retrieve(self, query: str, top_k: int = 5) -> List[Document]:
        query_embedding = (
            self._embedder.transform([query])[0].to_numpy().tolist()
        )
        select_query = f"""
            SELECT id, content, metadata, embedding
            FROM {self._table_identifier}
        """

        if self.database_name == ":memory:":
            results = self._conn.execute(select_query).fetchall()
        else:
            with duckdb.connect(self._database_path) as conn:
                results = conn.execute(select_query).fetchall()

        if not results:
            return []
        scores = self.similarity_scores(
            self._similarity, query_embedding, [row[3] for row in results]
        )
        indices = self.top_k_indices(scores, top_k, descending=True)
        top_results = [results[index] for index in indices]

        return [
            Document(
                id=row[0],
                content=row[1],
                metadata=json.loads(row[2]),
                embedding=Vector(value=row[3]),
            )
            for row in top_results
        ]

    @document_keywords
    def delete_document(self, doc_id: str) -> None:
        query = f"DELETE FROM {self._table_identifier} WHERE id = ?"
        if self.database_name == ":memory:":
            self._conn.execute(query, [doc_id])
        else:
            with duckdb.connect(self._database_path) as conn:
                conn.execute(query, [doc_id])

    def get_all_documents(self) -> List[Document]:
        query = f"SELECT id, content, metadata FROM {self._table_identifier}"
        if self.database_name == ":memory:":
            results = self._conn.execute(query).fetchall()
        else:
            with duckdb.connect(self._database_path) as conn:
                results = conn.execute(query).fetchall()

        return [
            Document(id=row[0], content=row[1], metadata=json.loads(row[2]))
            for row in results
        ]

    @document_keywords
    def update_document(self, doc_id: str, updated_document: Document) -> None:
        """Update an existing document in the DuckDB store."""
        try:
            data = self._prepare_document(updated_document)
            query = f"""
                UPDATE {self._table_identifier}
                SET content = ?, embedding = ?, metadata = ?
                WHERE id = ?
            """
            if self.database_name == ":memory:":
                self._conn.execute(
                    query,
                    [
                        data["content"],
                        data["embedding"],
                        data["metadata"],
                        doc_id,
                    ],
                )
            else:
                with duckdb.connect(self._database_path) as conn:
                    conn.execute(
                        query,
                        [
                            data["content"],
                            data["embedding"],
                            data["metadata"],
                            doc_id,
                        ],
                    )
        except Exception as e:
            raise RuntimeError(f"Failed to update document {doc_id}: {str(e)}")

    @classmethod
    def from_local(
        cls, database_path: str, table_name: str = "documents", **kwargs
    ):
        """Load a DuckDBVectorStore from a local file."""
        database_name = os.path.basename(database_path)
        persist_dir = os.path.dirname(database_path)
        return cls(
            database_name=database_name,
            table_name=table_name,
            persist_dir=persist_dir,
            **kwargs,
        )

    def model_dump_json(self, *args, **kwargs) -> str:
        """Override model_dump_json to ensure connection is closed before
        serialization."""
        self.disconnect()
        return super().model_dump_json(*args, **kwargs)
