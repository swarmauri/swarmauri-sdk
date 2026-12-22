"""Exercise registration, persistence and source inspection."""

import json
from importlib.metadata import entry_points

import pytest

from swarmauri_tool_getmethodbody import GetMethodBodyTool


pytestmark = pytest.mark.unit


def test_registration_and_serialization() -> None:
    (entry,) = entry_points(group="swarmauri.tools", name="GetMethodBodyTool")
    assert entry.load() is GetMethodBodyTool
    tool = GetMethodBodyTool()
    restored = GetMethodBodyTool.model_validate_json(tool.model_dump_json())
    assert restored.id == tool.id
    assert (restored.resource, restored.type) == ("Tool", "GetMethodBodyTool")
    assert [p.name for p in restored.parameters] == ["source", "method_name"]


@pytest.mark.parametrize("source", ["", "pass", "def broken(", "x = \0"])
def test_bad_or_missing_input(source: str) -> None:
    result = GetMethodBodyTool().call(source, "absent")
    assert "error" in result
    json.dumps(result)


def test_block_keeps_comments_strings_and_decorators() -> None:
    source = '''raise RuntimeError("never execute this")
class Store:
    @register("x")
    async def load(
        self, key: str = "a:b",
    ) -> dict[str, str]:  # header
        # comment before first statement
        """A docstring."""
        return {key: """one
two"""}  # keep this

    def next(self): ...
'''
    result = GetMethodBodyTool()(source, "Store.load")
    assert result["qualified_name"] == "Store.load"
    assert result["is_async"]
    assert (result["start_line"], result["end_line"]) == (3, 10)
    assert result["definition"] == "\n".join(source.splitlines()[2:10])
    assert result["body"] == "\n".join(source.splitlines()[6:10])
    json.dumps(result)


def test_one_line_unicode_header_and_multiline_expression() -> None:
    source = 'def café(n="λ"): return (\r\n    n[1:]\r\n)  # end\r\n'
    result = GetMethodBodyTool()(source, "café")
    assert result["body"] == "return (\r\n    n[1:]\r\n)  # end"


def test_multiple_statements_and_header_colons() -> None:
    result = GetMethodBodyTool()(
        "def f(a: dict = {'a': 1}): x = a; return x", "f"
    )
    assert result["body"] == "x = a; return x"


def test_lookup_is_by_full_lexical_path() -> None:
    source = """class A:
    def read(self): return 1
def outer():
    if enabled:
        class A:
            def read(self): return 2
"""
    tool = GetMethodBodyTool()
    error = tool(source, "read")["error"]
    assert "A.read (line 2)" in error and "outer.A.read (line 6)" in error
    assert tool(source, "outer.A.read")["body"] == "return 2"
    assert tool(source, "A.read")["body"] == "return 1"
    assert tool(source + "def read(): return 3", "read")["body"] == "return 3"
    assert "error" in tool(source, "outer.read")


def test_repeated_name_is_never_silently_selected() -> None:
    result = GetMethodBodyTool()("def f(): pass\ndef f(): return 1", "f")
    assert "line 1" in result["error"] and "line 2" in result["error"]


def test_tabs_and_crlf_are_preserved() -> None:
    source = "def f():\r\n\t# comment\r\n\treturn 0\r\n"
    assert (
        GetMethodBodyTool()(source, "f")["body"] == "\t# comment\r\n\treturn 0"
    )
