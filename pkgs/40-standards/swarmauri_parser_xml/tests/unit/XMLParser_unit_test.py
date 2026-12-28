import pytest

from swarmauri_parser_xml import XMLParser as Parser


@pytest.mark.unit
def test_ubc_resource():
    parser = Parser()
    assert parser.resource == "Parser"


@pytest.mark.unit
def test_ubc_type():
    parser = Parser()
    assert parser.type == "XMLParser"


@pytest.mark.unit
def test_serialization():
    element_tag = "test"
    parser = Parser(element_tag=element_tag)
    assert parser.id == Parser.model_validate_json(parser.model_dump_json()).id
    assert parser.element_tag == element_tag


@pytest.mark.unit
def test_parse():
    documents = Parser(element_tag="project").parse(
        "<root><project>stuff inside "
        "project</project><project>test</project></root>"
    )
    assert len(documents) == 2
    assert documents[0].resource == "Document"
    assert documents[0].content == "stuff inside project"
    assert documents[1].resource == "Document"
    assert documents[1].content == "test"


@pytest.mark.unit
def test_repeated_children_keep_document_order() -> None:
    (document,) = Parser(element_tag="article").parse(
        "<feed><article><title>SDK</title>"
        "<tag>python</tag><tag>ml</tag></article></feed>"
    )

    assert document.metadata == {"title": "SDK", "tag": ["python", "ml"]}
    assert document.content == "SDKpythonml"


@pytest.mark.unit
def test_empty_and_duplicate_values_are_kept_per_element() -> None:
    first, second = Parser(element_tag="article").parse(
        "<feed><other>ignored</other>"
        "<article><tag/><title>SDK<em>!</em></title>"
        "<tag>ml</tag><tag>ml</tag></article>"
        "<article><tag/><title>Second</title></article></feed>"
    )

    assert first.metadata == {"tag": [None, "ml", "ml"], "title": "SDK"}
    assert first.content == "SDK!mlml"
    assert second.metadata == {"tag": None, "title": "Second"}
    assert second.content == "Second"
