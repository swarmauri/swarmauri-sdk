import pytest

from swarmauri_chunker_sentence import SentenceChunker


@pytest.mark.unit
def test_ubc_resource():
    chunker = SentenceChunker()
    assert chunker.resource == "Chunker"


@pytest.mark.unit
def test_ubc_type():
    chunker = SentenceChunker()
    assert chunker.type == "SentenceChunker"


@pytest.mark.unit
def test_chunk_text():
    unchunked_text = (
        "A walk in the park is a nice start. After the walk, let us talk."
    )
    chunks = [
        "A walk in the park is a nice start.",
        "After the walk, let us talk.",
    ]
    assert SentenceChunker().chunk_text(unchunked_text) == chunks


@pytest.mark.unit
def test_chunk_text_trailing_whitespace():
    unchunked_text = "Hello.  "
    chunks = ["Hello."]
    assert SentenceChunker().chunk_text(unchunked_text) == chunks


@pytest.mark.unit
@pytest.mark.parametrize(
    "unchunked_text",
    [
        "",
        "   ",
    ],
)
def test_chunk_text_empty_and_whitespace_only(unchunked_text):
    assert SentenceChunker().chunk_text(unchunked_text) == []


@pytest.mark.unit
def test_serialization():
    chunker = SentenceChunker()
    assert (
        chunker.id
        == SentenceChunker.model_validate_json(chunker.model_dump_json()).id
    )


@pytest.mark.unit
@pytest.mark.parametrize(
    ("unchunked_text", "expected"),
    [
        (
            'She said, "Hello." Then she left.',
            ['She said, "Hello."', "Then she left."],
        ),
        (
            "She said, “Hello.” Then she left.",
            ["She said, “Hello.”", "Then she left."],
        ),
        ('"Ready?" We nodded.', ['"Ready?"', "We nodded."]),
        ("“Ready?” We nodded.", ["“Ready?”", "We nodded."]),
        ('"Go!" They ran.', ['"Go!"', "They ran."]),
        ("“Go!” They ran.", ["“Go!”", "They ran."]),
        (
            'She called it "easy" and smiled.',
            ['She called it "easy" and smiled.'],
        ),
        ('"That is it."', ['"That is it."']),
        ("The “U.S.” policy changed.", ["The “U.S.” policy changed."]),
        ('The "U.S." policy changed.', ['The "U.S." policy changed.']),
        (
            "Dr. Smith said, “Hello.” Then he left.",
            ["Dr. Smith said, “Hello.”", "Then he left."],
        ),
    ],
)
def test_chunk_text_quoted_sentences(unchunked_text, expected):
    assert SentenceChunker().chunk_text(unchunked_text) == expected
