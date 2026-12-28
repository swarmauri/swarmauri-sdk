from .IVectorStoreConnection import IVectorStoreConnection


class ICloudVectorStore(IVectorStoreConnection):
    """Specialize the connection contract for CloudVectorStore implementations."""
