from .IVectorStoreConnection import IVectorStoreConnection


class IPersistentVectorStore(IVectorStoreConnection):
    """Specialize the connection contract for PersistentVectorStore implementations."""
