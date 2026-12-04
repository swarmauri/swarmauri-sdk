from swarmauri_embedding_workspace.WorkspaceEmbedding import WorkspaceChunk
from swarmauri_vectorstore_workspace import WorkspaceVectorStore


def index_example(store: WorkspaceVectorStore):
    store.replace_file(
        "src/retries.py",
        "rev1",
        [WorkspaceChunk("src/retries.py", 0, 1, "retry", 4, 6)],
    )
    return store.search("retry", path_scope="src")
