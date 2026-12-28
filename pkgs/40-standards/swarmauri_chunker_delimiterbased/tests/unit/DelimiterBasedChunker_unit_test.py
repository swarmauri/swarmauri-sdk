import pytest
from pydantic import ValidationError

from swarmauri_chunker_delimiterbased import (
    DelimiterBasedChunker,
)


@pytest.mark.unit
def test_ubc_resource():
    chunker = DelimiterBasedChunker()
    assert chunker.resource == "Chunker"


@pytest.mark.unit
def test_ubc_type():
    chunker = DelimiterBasedChunker()
    assert chunker.type == "DelimiterBasedChunker"


@pytest.mark.unit
def test_chunk_text():
    unchunked_text = "question? test! period. run on"
    chunks = ["question?", "test!", "period.", "run on"]
    assert DelimiterBasedChunker().chunk_text(unchunked_text) == chunks


@pytest.mark.unit
def test_chunk_text_trailing_delimiter():
    unchunked_text = "Hello. "
    chunks = ["Hello."]
    assert DelimiterBasedChunker().chunk_text(unchunked_text) == chunks


@pytest.mark.unit
@pytest.mark.parametrize(
    "unchunked_text",
    [
        "",
        "   ",
    ],
)
def test_chunk_text_empty_and_whitespace_only(unchunked_text):
    assert DelimiterBasedChunker().chunk_text(unchunked_text) == []


@pytest.mark.unit
def test_serialization():
    chunker = DelimiterBasedChunker()
    assert (
        chunker.id
        == DelimiterBasedChunker.model_validate_json(
            chunker.model_dump_json()
        ).id
    )


@pytest.mark.unit
@pytest.mark.parametrize("delimiters", [[], [""], [".", ""]])
def test_reject_empty_delimiters(delimiters):
    with pytest.raises(ValidationError) as error:
        DelimiterBasedChunker(delimiters=delimiters)
    assert error.value.errors()[0]["loc"][0] == "delimiters"


@pytest.mark.unit
def test_literal_delimiters():
    chunker = DelimiterBasedChunker(delimiters=["||", "*", " "])
    assert chunker.chunk_text("a||b*c d") == ["a||", "b*", "c", "d"]


@pytest.mark.unit
def test_longer_delimiter_sharing_a_prefix_is_matched_whole():
    chunker = DelimiterBasedChunker(delimiters=[".", "..."])
    assert chunker.chunk_text("Wait... what. Okay") == [
        "Wait...",
        "what.",
        "Okay",
    ]


@pytest.mark.unit
@pytest.mark.parametrize("tokens", [["|", "||", "|||"], ["|||", "||", "|"]])
def test_adjacent_literal_prefixes_preserve_configuration(tokens):
    chunker = DelimiterBasedChunker(delimiters=tokens)
    assert chunker.chunk_text("a|||||b|") == ["a|||", "||", "b|"]
    assert chunker.delimiters == tokens


@pytest.mark.unit
def test_skip_escaped_delimiters_defaults_to_false():
    assert DelimiterBasedChunker().skip_escaped_delimiters is False


@pytest.mark.unit
def test_default_splits_on_escaped_delimiters():
    chunker = DelimiterBasedChunker(delimiters=[","])
    assert chunker.chunk_text("a\\,b,c") == ["a\\,", "b,", "c"]


@pytest.mark.unit
@pytest.mark.parametrize(
    "text, expected",
    [
        ("a,b", ["a,", "b"]),
        ("a\\,b,c", ["a\\,b,", "c"]),
        ("a\\\\,b,c", ["a\\\\,", "b,", "c"]),
        ("a\\\\\\,b,c", ["a\\\\\\,b,", "c"]),
    ],
)
def test_skip_escaped_delimiters_backslash_parity(text, expected):
    chunker = DelimiterBasedChunker(
        delimiters=[","], skip_escaped_delimiters=True
    )
    assert chunker.chunk_text(text) == expected


@pytest.mark.unit
def test_skip_escaped_multi_character_delimiter_is_consumed_whole():
    chunker = DelimiterBasedChunker(
        delimiters=["...", "."], skip_escaped_delimiters=True
    )
    assert chunker.chunk_text("a\\...b. c") == ["a\\...b.", "c"]


@pytest.mark.unit
def test_skip_escaped_delimiters_with_overlapping_delimiters_unescaped():
    chunker = DelimiterBasedChunker(
        delimiters=[".", "..."], skip_escaped_delimiters=True
    )
    assert chunker.chunk_text("Wait... what. Okay") == [
        "Wait...",
        "what.",
        "Okay",
    ]


@pytest.mark.unit
def test_skip_escaped_delimiters_keeps_metacharacters_literal():
    chunker = DelimiterBasedChunker(
        delimiters=["||", "*"], skip_escaped_delimiters=True
    )
    assert chunker.chunk_text("a\\||b||c\\*d*e") == [
        "a\\||b||",
        "c\\*d*",
        "e",
    ]


@pytest.mark.unit
def test_skip_escaped_delimiters_backslash_at_start_and_end():
    chunker = DelimiterBasedChunker(
        delimiters=[","], skip_escaped_delimiters=True
    )
    assert chunker.chunk_text("\\,a,b\\") == ["\\,a,", "b\\"]
    assert chunker.chunk_text("\\\\,a") == ["\\\\,", "a"]
    assert chunker.chunk_text("a\\") == ["a\\"]


@pytest.mark.unit
def test_skip_escaped_delimiters_trailing_whitespace_and_empty_input():
    chunker = DelimiterBasedChunker(
        delimiters=[","], skip_escaped_delimiters=True
    )
    assert chunker.chunk_text("a\\, b, ") == ["a\\, b,"]
    assert chunker.chunk_text("") == []
    assert chunker.chunk_text("  ") == []


@pytest.mark.unit
def test_skip_escaped_delimiters_longest_first_with_backslash_delimiter():
    chunker = DelimiterBasedChunker(
        delimiters=["\\,", ","], skip_escaped_delimiters=True
    )
    assert chunker.chunk_text("a\\,b") == ["a\\,", "b"]


@pytest.mark.unit
def test_skip_escaped_delimiters_long_backslash_run_without_delimiter():
    chunker = DelimiterBasedChunker(
        delimiters=[","], skip_escaped_delimiters=True
    )
    text = "\\" * 50000 + "x"
    assert chunker.chunk_text(text) == [text]


@pytest.mark.unit
@pytest.mark.parametrize(
    "text, expected",
    [
        (r"a\x\,b,c", [r"a\x\,b,", "c"]),
        (r"a\x\\,b,c", [r"a\x\\,", "b,", "c"]),
    ],
)
def test_skipped_delimiter_preserves_backslash_parity(text, expected):
    chunker = DelimiterBasedChunker(
        delimiters=["x\\", ","], skip_escaped_delimiters=True
    )
    assert chunker.chunk_text(text) == expected


@pytest.mark.unit
def test_backslash_run_spans_adjacent_delimiters():
    chunker = DelimiterBasedChunker(
        delimiters=["\\", ","], skip_escaped_delimiters=True
    )
    assert chunker.chunk_text(r"a\\\,b,c") == ["a\\", "\\\\", ",b,", "c"]
