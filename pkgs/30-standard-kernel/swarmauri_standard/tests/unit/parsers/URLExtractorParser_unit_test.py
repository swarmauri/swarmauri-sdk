import pytest

from swarmauri_standard.parsers.URLExtractorParser import (
    URLExtractorParser as Parser,
)


@pytest.mark.unit
def test_ubc_resource():
    parser = Parser()
    assert parser.resource == "Parser"


@pytest.mark.unit
def test_ubc_type():
    parser = Parser()
    assert parser.type == "URLExtractorParser"


@pytest.mark.unit
def test_serialization():
    parser = Parser()
    assert parser.id == Parser.model_validate_json(parser.model_dump_json()).id


@pytest.mark.unit
def test_parse():
    documents = Parser().parse(
        "https://www.swarmauri_standard.com, swarmauri_standard.app, and "
        "swarmauri_standard agents."
    )
    assert len(documents) == 1
    assert documents[0].resource == "Document"
    assert documents[0].content == "https://www.swarmauri_standard.com"
    assert documents[0].metadata["source"] == "URLExtractor"


@pytest.mark.unit
@pytest.mark.parametrize(
    "text, expected",
    [
        (
            "See https://example.com:8080/docs?q=one#intro, then http://example.org.",
            [
                "https://example.com:8080/docs?q=one#intro",
                "http://example.org",
            ],
        ),
        ("Visit https://example.com today", ["https://example.com"]),
        (
            "Get http://example.com/v1.2/a%20b?a=1&b=2 now.",
            ["http://example.com/v1.2/a%20b?a=1&b=2"],
        ),
        (
            "Try https://a.test/x, or http://b.test/y! Done.",
            ["https://a.test/x", "http://b.test/y"],
        ),
        ("(see https://example.com/docs)", ["https://example.com/docs"]),
        ("[x](https://example.com)", ["https://example.com"]),
        (
            "Read https://en.wikipedia.org/wiki/Foo_(bar) now.",
            ["https://en.wikipedia.org/wiki/Foo_(bar)"],
        ),
    ],
)
def test_parse_preserves_complete_urls(text, expected):
    documents = Parser().parse(text)
    assert [doc.content for doc in documents] == expected
    assert all(doc.metadata["source"] == "URLExtractor" for doc in documents)
