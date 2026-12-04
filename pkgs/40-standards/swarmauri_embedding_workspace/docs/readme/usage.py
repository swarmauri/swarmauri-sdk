from swarmauri_base.vectors.VectorBase import VectorBase
from swarmauri_embedding_workspace.WorkspaceEmbedding import (
    WorkspaceChunk,
    WorkspaceEmbedding,
)


def encode(text):
    return VectorBase(value=[float(len(text)), 1.0])


embedding = WorkspaceEmbedding(
    content_encoder=encode, content_dimensions=2, encoder_revision="demo-1"
)
chunk = WorkspaceChunk("src/retries.py", 0, 1, "retry", 1, 1)
print(len(embedding.infer_vector(chunk).value))
