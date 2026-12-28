import json
from typing import List, Literal, Optional, Union

import numpy as np
import redis
from pydantic import PrivateAttr
from redis.commands.search.field import TextField, VectorField

try:
    # redis<6 uses camelCase module name
    from redis.commands.search.indexDefinition import (
        IndexDefinition,
        IndexType,
    )
except ImportError:
    # redis>=6 uses snake_case module name
    from redis.commands.search.index_definition import (
        IndexDefinition,
        IndexType,
    )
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
from swarmauri_document_default import Document
from swarmauri_similarity_cosine import CosineSimilarity
from swarmauri_vector_default import Vector


@ComponentBase.register_type(VectorStoreBase, "RedisVectorStore")
class RedisVectorStore(
    VectorStoreSaveLoadMixin, VectorStoreRetrieveMixin, VectorStoreBase
):
    type: Literal["RedisVectorStore"] = "RedisVectorStore"
    index_name: str = "documents_index"
    embedding_dimension: int = 8000  # Default embedding dimension

    # Private attributes
    _similarity: CosineSimilarity = PrivateAttr(
        default_factory=CosineSimilarity
    )
    _redis_client: Optional[redis.Redis] = PrivateAttr(default=None)

    # Configuration attributes with default values
    redis_host: str = "localhost"
    redis_port: int = 6379
    redis_password: Optional[str] = None

    def __init__(self, *, embedder=None, **kwargs):
        super().__init__(**kwargs)
        if embedder is None:
            from swarmauri_embedding_doc2vec.Doc2VecEmbedding import (
                Doc2VecEmbedding,
            )

            embedder = Doc2VecEmbedding(vector_size=self.embedding_dimension)
        self._embedder = embedder

        # Initialize Redis client using class attributes
        self.connect()

        # Setup Redis Search index
        vector_field = VectorField(
            "embedding",
            "FLAT",
            {
                "TYPE": "FLOAT32",
                "DIM": self.embedding_dimension,
                "DISTANCE_METRIC": "COSINE",
            },
        )
        text_field = TextField("content")

        try:
            self._redis_client.ft(self.index_name).info()
            print(f"Index '{self.index_name}' exists.")
        except Exception:
            print(
                f"Index '{self.index_name}' does not exist. Creating index..."
            )
            schema = (text_field, vector_field)
            definition = IndexDefinition(
                prefix=["doc:"], index_type=IndexType.HASH
            )
            self._redis_client.ft(self.index_name).create_index(
                fields=schema, definition=definition
            )
            print(f"Index '{self.index_name}' created successfully.")

    def connect(self) -> None:
        """
        Establishes a connection to the Redis server using class attributes.
        """
        try:
            self._redis_client = redis.Redis(
                host=self.redis_host,
                port=self.redis_port,
                password=self.redis_password,
                decode_responses=False,  # For binary data
            )
            # Test the connection
            self._redis_client.ping()
            print("Connected to Redis successfully.")
        except Exception as e:
            print(f"Failed to connect to Redis: {e}")
            raise

    def disconnect(self) -> None:
        """
        Disconnects from the Redis server.
        """
        if self._redis_client:
            self._redis_client.close()
            self._redis_client = None
            print("Disconnected from Redis.")

    def _doc_key(self, document_id: str) -> str:
        return f"doc:{document_id}"

    def add_document(self, document: Document) -> None:
        doc = document
        pipeline = self._redis_client.pipeline()

        # Embed the document content
        embedding = self._embedder.fit_transform([doc.content])[0]

        if isinstance(embedding, Vector):
            embedding = embedding.value
        metadata = doc.metadata

        # print("METADATA ::::::::::::::::::::", metadata)
        doc_key = self._doc_key(doc.id)
        # print("DOC KEY ::::::::::::::::::::", doc_key)
        pipeline.hset(
            doc_key,
            mapping={
                "content": doc.content,
                "metadata": json.dumps(metadata),  # Store metadata as JSON
                "embedding": np.array(
                    embedding, dtype=np.float32
                ).tobytes(),  # Convert embedding values to bytes
            },
        )
        pipeline.execute()

    def add_documents(self, documents: List[Document]) -> None:
        pipeline = self._redis_client.pipeline()
        for doc in documents:
            if not doc.content:
                continue
            # Embed the document content
            embedding = self._embedder.fit_transform([doc.content])[0]

            if isinstance(embedding, Vector):
                embedding = embedding.value
            metadata = {doc.metadata}

            doc_key = self._doc_key(doc.id)
            pipeline.hset(
                doc_key,
                mapping={
                    "content": doc.content,
                    "metadata": json.dumps(metadata),
                    "embedding": np.array(
                        embedding, dtype=np.float32
                    ).tobytes(),
                },
            )
        pipeline.execute()

    @document_keywords
    def get_document(self, doc_id: str) -> Union[Document, None]:
        doc_key = self._doc_key(doc_id)
        data = self._redis_client.hgetall(doc_key)
        if not data:
            return None

        metadata_raw = data.get(b"metadata", b"{}").decode("utf-8")
        metadata = json.loads(metadata_raw)

        content = data.get(b"content", b"").decode("utf-8")
        # print("METAAAAAAA ::::::::::::", metadata)

        embedding_bytes = data.get(b"embedding")
        if embedding_bytes:
            embedding = Vector(
                value=np.frombuffer(embedding_bytes, dtype=np.float32).tolist()
            )
        else:
            embedding = None
        return Document(
            id=doc_id, content=content, metadata=metadata, embedding=embedding
        )

    def get_all_documents(self) -> List[Document]:
        cursor = "0"
        documents = []
        while cursor != 0:
            cursor, keys = self._redis_client.scan(
                cursor=cursor, match="doc:*", count=1000
            )
            for key in keys:
                data = self._redis_client.hgetall(key)
                if not data:
                    continue
                doc_id = key.decode("utf-8").split("doc:")[1]
                metadata_raw = data.get(b"metadata", b"{}").decode("utf-8")
                metadata = json.loads(metadata_raw)
                content = data.get(b"content", b"").decode("utf-8")
                embedding_bytes = data.get(b"embedding")
                if embedding_bytes:
                    embedding = Vector(
                        value=np.frombuffer(
                            embedding_bytes, dtype=np.float32
                        ).tolist()
                    )
                else:
                    embedding = None
                document = Document(
                    id=doc_id,
                    content=content,
                    metadata=metadata,
                    embedding=embedding,
                )
                documents.append(document)
        return documents

    @document_keywords
    def delete_document(self, doc_id: str) -> None:
        doc_key = self._doc_key(doc_id)
        self._redis_client.delete(doc_key)

    @document_keywords
    def update_document(
        self,
        doc_id: str | Document | None = None,
        updated_document: Document | None = None,
    ) -> None:
        """Also accept the legacy document-only call."""
        if isinstance(doc_id, Document):
            if updated_document is not None:
                raise TypeError("Duplicate document")
            updated_document = doc_id
            doc_id = updated_document.id
        if updated_document is None:
            raise TypeError("An updated document is required")
        if doc_id is not None and updated_document.id != doc_id:
            raise ValueError("Document ID mismatch")
        if not self._redis_client.exists(self._doc_key(updated_document.id)):
            raise ValueError(
                f"Document with id {updated_document.id} does not exist."
            )
        self.add_documents([updated_document])

    def cosine_similarity(self, vec1, vec2):
        # Preserve Redis's neutral score for missing vector magnitude.
        if not np.any(vec1) or not np.any(vec2):
            return 0.0
        return self._similarity.similarity(vec1, vec2)

    def retrieve(self, query: str, top_k: int = 5) -> List[Document]:
        query_vector = self._embedder.infer_vector(query)

        documents = [
            doc
            for doc in self.get_all_documents()
            if doc.embedding is not None
        ]
        scores = [
            self.cosine_similarity(query_vector.value, doc.embedding.value)
            for doc in documents
        ]
        indices = self.top_k_indices(scores, top_k, descending=True)
        return [documents[i] for i in indices]
