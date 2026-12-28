import re

import pytest

from swarmauri_parser_regex import RegExParser as Parser


@pytest.mark.unit
def test_ubc_resource():
    # Define a pattern to match email addresses
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

    # Create an instance of RegExParser with the email pattern
    parser = Parser(pattern=email_pattern)
    assert parser.resource == "Parser"


@pytest.mark.unit
def test_ubc_type():
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

    # Create an instance of RegExParser with the email pattern
    parser = Parser(pattern=email_pattern)
    assert parser.type == "RegExParser"


@pytest.mark.unit
def test_serialization():
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

    # Create an instance of RegExParser with the email pattern
    parser = Parser(pattern=email_pattern)
    assert parser.id == Parser.model_validate_json(parser.model_dump_json()).id


@pytest.mark.unit
def test_parse():
    # Define a pattern to match email addresses
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

    # Create an instance of RegExParser with the email pattern
    parser = Parser(pattern=email_pattern)

    # Example text to parse
    text = """
    Here are some email addresses:
    alice@example.com
    bob.smith@work-email.org
    contact@company.co.uk
    """
    # Parse the text
    documents = parser.parse(text)

    assert documents[0].content == "alice@example.com"
    assert documents[1].content == "bob.smith@work-email.org"
    assert documents[2].content == "contact@company.co.uk"
    assert documents[0].resource == "Document"


@pytest.mark.unit
def test_multiple_groups_preserve_matches_and_captures() -> None:
    parser = Parser(pattern=re.compile(r"(\w+)=(\d+)"))

    documents = parser.parse("x=12 y=34")

    assert [(doc.content, doc.metadata) for doc in documents] == [
        ("x=12", {"groups": ["x", "12"]}),
        ("y=34", {"groups": ["y", "34"]}),
    ]
    assert parser.parse("no matches") == []


@pytest.mark.unit
def test_unmatched_group_keeps_its_position() -> None:
    parser = Parser(pattern=re.compile(r"(\w+)=([+-])?(\d+)"))

    (document,) = parser.parse("x=12")

    assert document.content == "x=12"
    assert document.metadata["groups"] == ["x", None, "12"]


@pytest.mark.unit
@pytest.mark.parametrize(
    "pattern, expected",
    [(r"x=\d+", "x=12"), (r"x=(\d+)", "12"), (r"x=([+-])?\d+", "")],
)
def test_zero_or_one_group_preserves_findall_behavior(
    pattern: str, expected: str
) -> None:
    (document,) = Parser(pattern=re.compile(pattern)).parse("x=12")

    assert document.content == expected
    assert document.metadata == {}
