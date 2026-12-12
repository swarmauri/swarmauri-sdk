import pytest
from pydantic import ValidationError

from swarmauri_standard.chunkers.SlidingWindowChunker import (
    SlidingWindowChunker,
)


@pytest.mark.unit
def test_ubc_resource():
    chunker = SlidingWindowChunker()
    assert chunker.resource == "Chunker"


@pytest.mark.unit
def test_ubc_type():
    chunker = SlidingWindowChunker()
    assert chunker.type == "SlidingWindowChunker"


@pytest.mark.unit
@pytest.mark.parametrize("field", ["window_size", "step_size"])
@pytest.mark.parametrize("value", [0, -1, 1.5, 1.0, "1", True])
@pytest.mark.parametrize("overlap", [False, True])
def test_invalid_size_rejected_at_construction(field, value, overlap):
    with pytest.raises(ValidationError) as error:
        SlidingWindowChunker(overlap=overlap, **{field: value})
    assert error.value.errors()[0]["loc"] == (field,)


@pytest.mark.unit
def test_single_word_windows():
    chunker = SlidingWindowChunker(window_size=1, step_size=1, overlap=True)
    assert chunker.chunk_text("one two three") == ["one", "two", "three"]


@pytest.mark.unit
def test_step_size_only_advances_overlapping_windows():
    sizes = {"window_size": 2, "step_size": 1}
    text = "one two three"
    assert SlidingWindowChunker(**sizes, overlap=True).chunk_text(text) == [
        "one two",
        "two three",
    ]
    assert SlidingWindowChunker(**sizes, overlap=False).chunk_text(text) == [
        "one two"
    ]


@pytest.mark.unit
def test_chunk_text_drops_partial_window():
    chunker = SlidingWindowChunker(window_size=2)
    assert chunker.chunk_text("one two three") == ["one two"]


@pytest.mark.unit
def test_chunk_text():
    unchunked_text = "abcdefghijklmnopqsrtuvwxyz012345 "
    assert len(SlidingWindowChunker().chunk_text(unchunked_text * 512)) == 2


@pytest.mark.unit
def test_chunk_text_overlap():
    unchunked_text = "abcdefghijklmnopqsrtuvwxyz012345 "
    assert (
        len(
            SlidingWindowChunker(overlap=True, step_size=21).chunk_text(
                unchunked_text * 512
            )
        )
        == 13
    )


@pytest.mark.unit
def test_serialization():
    step_size = 21
    overlap = True
    chunker = SlidingWindowChunker(overlap=overlap, step_size=step_size)
    assert (
        chunker.id
        == SlidingWindowChunker.model_validate_json(
            chunker.model_dump_json()
        ).id
    )
    assert chunker.step_size == step_size
    assert chunker.overlap == overlap
