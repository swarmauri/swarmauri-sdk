"""Exercise registration, persistence and source inspection."""

import ast
import importlib
import json
from importlib.metadata import entry_points
from unittest.mock import Mock

import pytest

from swarmauri_tool_getclassinfo import GetClassInfoTool


pytestmark = pytest.mark.unit


def test_registration_and_serialization() -> None:
    (entry,) = entry_points(group="swarmauri.tools", name="GetClassInfoTool")
    assert entry.load() is GetClassInfoTool
    tool = GetClassInfoTool()
    restored = GetClassInfoTool.model_validate_json(tool.model_dump_json())
    assert restored.id == tool.id
    assert (restored.resource, restored.type) == ("Tool", "GetClassInfoTool")
    assert [p.name for p in restored.parameters] == ["source", "class_name"]


@pytest.mark.parametrize("source", ["", "pass", "def broken(", "x = \0"])
def test_bad_or_missing_input(source: str) -> None:
    result = GetClassInfoTool().call(source, "absent")
    assert "error" in result
    json.dumps(result)


def test_relationships_and_methods_are_static_and_serializable() -> None:
    result = GetClassInfoTool()(
        '''raise RuntimeError("never import me")
@register("item")
class Item(domain.Base[int], Audit, metaclass=Meta):
    """A record."""
    code: str
    active = True
    @property
    def label(self) -> str:
        return self.code
    @classmethod
    async def load(cls, key: str, /, *, limit=1) -> Item:
        return cls(key)
''',
        "Item",
    )
    assert result["bases"] == ["domain.Base[int]", "Audit"]
    assert result["keywords"] == ["metaclass=Meta"]
    assert result["docstring"] == "A record."
    assert result["decorators"] == ["register('item')"]
    assert result["attributes"] == [
        {"name": "code", "annotation": "str", "line": 5},
        {"name": "active", "annotation": None, "line": 6},
    ]
    prop, method = result["methods"]
    assert prop["decorators"] == ["property"]
    assert method["is_async"] and method["returns"] == "Item"
    assert method["parameters"] == "cls, key: str, /, *, limit=1"
    assert method["decorators"] == ["classmethod"]
    assert json.loads(json.dumps(result)) == result


def test_class_suite_does_not_leak_nested_bindings() -> None:
    source = """class Outer:
    a = b = 0
    if DEBUG:
        x, *others = values
        def debug(self):
            inner = 2
            def hidden(): ...
    class Inner:
        y = 1
        def run(self): ...
    config.name = 'ignored'
"""
    tool = GetClassInfoTool()
    outer = tool(source, "Outer")
    assert [a["name"] for a in outer["attributes"]] == [
        "a",
        "b",
        "x",
        "others",
    ]
    assert outer["nested_classes"] == ["Inner"]
    assert [m["name"] for m in outer["methods"]] == ["debug"]
    assert tool(source, "Inner")["qualified_name"] == "Outer.Inner"
    assert tool(source, "Outer.Inner")["attributes"][0]["name"] == "y"


def test_reference_candidates_exclude_writes_comments_and_strings() -> None:
    source = """class Row: pass
value = Row()
class Copy(Row): pass
# Row()
name = "Row"
other.Row = Row
copy = other.Row()
"""
    assert GetClassInfoTool()(source, "Row")["references"] == [
        {"line": 2, "expression": "Row"},
        {"line": 3, "expression": "Row"},
        {"line": 6, "expression": "Row"},
        {"line": 7, "expression": "other.Row"},
    ]


def test_scopes_must_be_unambiguous() -> None:
    source = """def make():
    class Row: pass
class Items:
    class Row: pass
"""
    tool = GetClassInfoTool()
    error = tool(source, "Row")["error"]
    assert "make.Row" in error and "Items.Row" in error
    assert tool(source, "make.Row")["line"] == 2
    assert tool(source + "class Row: pass", "Row")["line"] == 5
    assert "error" in tool(source * 2, "Items.Row")
    assert "error" in tool(source, "other.Items.Row")


_UTF8_SOURCE = "class Row: pass  # \u00e9"
_BYTE_BUDGET = len(_UTF8_SOURCE.encode("utf-8"))


def test_exact_utf8_budget(monkeypatch) -> None:
    module = importlib.import_module(GetClassInfoTool.__module__)
    monkeypatch.setattr(module, "_MAX_BYTES", _BYTE_BUDGET)
    assert GetClassInfoTool()(_UTF8_SOURCE, "Row")["name"] == "Row"


@pytest.mark.parametrize(
    "invalid, message",
    [
        (_UTF8_SOURCE + "\n", "Source exceeds 2 MiB."),
        ("\ud800", "Supply valid UTF-8 source text."),
    ],
)
def test_invalid_source_never_parsed(monkeypatch, invalid, message) -> None:
    module = importlib.import_module(GetClassInfoTool.__module__)
    monkeypatch.setattr(module, "_MAX_BYTES", _BYTE_BUDGET)
    parser = Mock()
    monkeypatch.setattr(module, "ast", parser)
    assert GetClassInfoTool()(invalid, "Row") == {"error": message}
    parser.parse.assert_not_called()


def test_exact_reference_limit_preserves_source_order(monkeypatch) -> None:
    module = importlib.import_module(GetClassInfoTool.__module__)
    monkeypatch.setattr(module, "_MAX_REFERENCES", 2)
    source = "class Row: pass\nif flag:\n    other.Row()\nRow()"
    assert GetClassInfoTool()(source, "Row")["references"] == [
        {"line": 3, "expression": "other.Row"},
        {"line": 4, "expression": "Row"},
    ]


def test_excess_reference_stops_before_rendering(monkeypatch) -> None:
    module = importlib.import_module(GetClassInfoTool.__module__)
    monkeypatch.setattr(module, "_MAX_REFERENCES", 2)
    walk = ast.walk

    def checked_walk(tree):
        yield from walk(tree)
        pytest.fail("Traversal continued past the third match")

    with monkeypatch.context() as patch:
        patch.setattr(ast, "walk", checked_walk)
        patch.setattr(ast, "unparse", Mock(side_effect=AssertionError))
        result = GetClassInfoTool()(
            "class Row: pass\nRow, other.Row, Row", "Row"
        )
    assert result == {"error": "Too many reference candidates."}
