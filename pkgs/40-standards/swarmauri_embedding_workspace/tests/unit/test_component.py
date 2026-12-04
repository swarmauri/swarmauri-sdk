from swarmauri_base.vectors.VectorBase import VectorBase
from swarmauri_embedding_workspace import (
    WorkspaceChunk,
    WorkspaceEmbedding,
    WorkspaceQuery,
)


def test_query_masks_and_hierarchy():
    make = WorkspaceEmbedding(
        content_encoder=lambda _: VectorBase(value=[1, 0]),
        content_dimensions=2,
        encoder_revision="fixture",
    )
    first = make.infer_vector(WorkspaceChunk("src/a.py", 0, 2, "same", 1, 2))
    last = make.infer_vector(WorkspaceChunk("src/a.py", 1, 2, "same", 3, 4))
    assert make.infer_vector("same").dot(first) == make.infer_vector(
        "same"
    ).dot(last)
    end = make.infer_vector(
        WorkspaceQuery(path="src/a.py", relative_position=1)
    )
    assert end.dot(last) > end.dot(first)
    assert len(first.value) == make.dimensions
    assert [vector.value for vector in make.transform("same")] == [
        make.infer_vector("same").value
    ]
