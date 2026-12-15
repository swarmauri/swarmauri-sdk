import pytest

from swarmauri_chunker_mdsnippet import MdSnippetChunker


@pytest.mark.unit
def test_ubc_resource():
    chunker = MdSnippetChunker()
    assert chunker.resource == "Chunker"


@pytest.mark.unit
def test_ubc_type():
    chunker = MdSnippetChunker()
    assert chunker.type == "MdSnippetChunker"


@pytest.mark.unit
def test_chunk_text():
    unchunked_text = """
```python

print('hello world')

```

Above is an example of some code.

```bash
echo 'test'
```

Here we have some text:

```md
# Hello
- list item
- list item
```
"""
    chunks = [("", "python", "\nprint('hello world')\n")]
    assert (
        MdSnippetChunker(language="python").chunk_text(unchunked_text)
        == chunks
    )


@pytest.mark.unit
def test_chunk_text_2():
    unchunked_text = """
```python

print('hello world')

```

Above is an example of some code.

```bash
echo 'test'
```

Here we have some text:

```md
# Hello
- list item
- list item
```
"""
    chunks = [
        ("", "python", "\nprint('hello world')\n"),
        ("Above is an example of some code.", "bash", "echo 'test'"),
        (
            "Here we have some text:",
            "md",
            "# Hello\n- list item\n- list item",
        ),
    ]
    assert MdSnippetChunker().chunk_text(unchunked_text) == chunks


@pytest.mark.unit
def test_chunk_text_pairs_preceding_comment_when_text_starts_with_fence():
    unchunked_text = (
        "```python\nprint(1)\n```\nSecond comment\n```bash\necho 2\n```"
    )
    assert MdSnippetChunker().chunk_text(unchunked_text) == [
        ("", "python", "print(1)"),
        ("Second comment", "bash", "echo 2"),
    ]


@pytest.mark.unit
@pytest.mark.parametrize("first_comment", ["First comment", ""])
def test_chunk_text_multiple_filtered_blocks(first_comment):
    unchunked_text = f"""{first_comment}
```python
print(1)
```
Second comment
```python
print(2)
```
""".lstrip()
    assert MdSnippetChunker(language="python").chunk_text(unchunked_text) == [
        (first_comment, "python", "print(1)"),
        ("Second comment", "python", "print(2)"),
    ]


@pytest.mark.unit
def test_serialization():
    chunker = MdSnippetChunker()
    assert (
        chunker.id
        == MdSnippetChunker.model_validate_json(chunker.model_dump_json()).id
    )


@pytest.mark.unit
def test_filtered_comments_exclude_skipped_blocks():
    text = "```python\nx\n```\nExample\n```c++\ny\n```"
    assert MdSnippetChunker(language="c++").chunk_text(text) == [
        ("Example", "c++", "y")
    ]
    assert MdSnippetChunker(language="py").chunk_text(text) == []


@pytest.mark.unit
@pytest.mark.parametrize("marker", ["```", "~~~"])
def test_escaped_inline_and_indented_markers_are_prose(marker):
    prose = f"\\{marker}py\ninline {marker}\n    {marker}py"
    text = f"{prose}\n{marker}py info\nx\n{marker}"
    assert MdSnippetChunker().chunk_text(text) == [(prose, "py", "x")]


@pytest.mark.unit
def test_only_matching_standalone_fence_closes_block():
    code = "print('```')\n~~~\n```\n```` trailing text\n\\````"
    text = f"Example\n````md\n{code}\n`````  \n"
    assert MdSnippetChunker().chunk_text(text) == [("Example", "md", code)]


@pytest.mark.unit
def test_code_preserves_whitespace_beyond_fence_indent():
    text = "  ~~~ c++ title\r\n      a  \r\n b\r\n\tend \r\n ~~~"
    assert MdSnippetChunker(language="c++").chunk_text(text) == [
        ("", "c++", "    a  \r\nb\r\n\tend ")
    ]
    assert MdSnippetChunker(language=".*").chunk_text(text) == []


@pytest.mark.unit
def test_empty_fence_and_incomplete_block():
    text = "```\n```\nUnfinished\n~~~py\nx"
    assert MdSnippetChunker().chunk_text(text) == [("", "", "")]


@pytest.mark.unit
@pytest.mark.parametrize(
    ("outer", "example"),
    [
        pytest.param(
            "````", "```markdown\n## Nested **heading**\n```", id="markdown"
        ),
        pytest.param(
            "````", "```python\nif ready:\n    run()\n```", id="python"
        ),
        pytest.param("```", "~~~markdown\n# Example\n~~~", id="inner-tilde"),
        pytest.param("~~~", "```markdown\n# Example\n```", id="outer-tilde"),
        pytest.param(
            "`````",
            "````markdown\nExample\n```js\nrun();\n```\nEnd example\n````",
            id="multiple-depths",
        ),
    ],
)
def test_nested_fences_remain_literal_markdown(outer, example):
    body = f"Before\n\n{example}\n\nAfter"
    text = f"Guide\n{outer}markdown\n{body}\n{outer}"
    assert MdSnippetChunker().chunk_text(text) == [("Guide", "markdown", body)]


@pytest.mark.unit
def test_language_filter_skips_nested_example_and_finds_next_peer():
    text = (
        "````markdown\n```python\nexample()\n```\n````\n"
        "Run this\n```python\nactual()\n```"
    )
    assert MdSnippetChunker(language="python").chunk_text(text) == [
        ("Run this", "python", "actual()")
    ]
