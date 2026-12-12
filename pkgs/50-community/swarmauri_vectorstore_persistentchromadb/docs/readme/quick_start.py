import os

from swarmauri_standard.documents.Document import Document
from swarmauri_vectorstore_persistentchromadb import (
    PersistentChromaDBVectorStore,
)

# Initialize the vector store
vector_store = PersistentChromaDBVectorStore(
    server_url=os.getenv("CHROMADB_URL"),
    collection_name="my_collection",
    vector_size=100,
)

# Connect to the store
vector_store.connect()

# Add documents
documents = [
    Document(content="first document"),
    Document(content="second document"),
    Document(content="third document"),
]
vector_store.add_documents(documents)

# Retrieve similar documents
results = vector_store.retrieve(query="document", top_k=2)
