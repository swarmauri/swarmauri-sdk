"""Exercise registration, persistence and source inspection."""

import json
from importlib.metadata import entry_points

import pytest

from swarmauri_tool_getrelevantcode import GetRelevantCodeTool


pytestmark = pytest.mark.unit


def test_registration_and_serialization() -> None:
    (entry,) = entry_points(
        group="swarmauri.tools", name="GetRelevantCodeTool"
    )
    assert entry.load() is GetRelevantCodeTool
    tool = GetRelevantCodeTool()
    restored = GetRelevantCodeTool.model_validate_json(tool.model_dump_json())
    assert restored.id == tool.id
    assert (restored.resource, restored.type) == (
        "Tool",
        "GetRelevantCodeTool",
    )
    assert [p.name for p in restored.parameters] == [
        "sources",
        "query",
        "context_lines",
    ]


def test_nested_scopes_and_source_order() -> None:
    sources = {
        "b.py": """raise RuntimeError("never import")
class Store:
    def save(self):
        async def task():
            self.save()
        return task
""",
        "a.py": """# save()
save = "save()"
store.save = 1
result = save(store.save)
""",
    }
    result = GetRelevantCodeTool().call(sources, "save", context_lines=0)
    assert [
        (m["file"], m["line"], m["kind"], m["scope"])
        for m in result["matches"]
    ] == [
        ("b.py", 3, "definition", "Store"),
        ("b.py", 5, "call", "Store.save.task"),
        ("a.py", 4, "call", ""),
        ("a.py", 4, "reference", ""),
    ]
    assert not result["errors"] and not result["truncated"]
    assert result["matches"][1]["snippet"] == "            self.save()"
    assert json.loads(json.dumps(result)) == result


def test_dotted_expression_and_multiline_window() -> None:
    source = "other.save()\r\n(store\r\n .save())\r\nobj.store.save()\r\n"
    tool = GetRelevantCodeTool()
    (first,) = tool({"x.py": source}, "store.save", 1)["matches"]
    assert first == {
        "file": "x.py",
        "scope": "",
        "kind": "call",
        "line": 3,
        "start_line": 2,
        "end_line": 4,
        "snippet": "(store\n .save())\nobj.store.save()",
    }
    assert tool({"x.py": source}, "Store.save")["matches"] == []


def test_invalid_module_does_not_hide_a_later_match() -> None:
    result = GetRelevantCodeTool()(
        {"bad": "def !", "good": "class A:\n    def f(self): ...\n"}, "A.f", 8
    )
    assert list(result["errors"]) == ["bad"]
    (match,) = result["matches"]
    assert (match["start_line"], match["end_line"]) == (1, 2)


def test_decorators_and_defaults_belong_to_outer_scope() -> None:
    result = GetRelevantCodeTool()(
        {"x": "@run()\ndef f(x=run()):\n    return run()"}, "run"
    )
    assert [m["scope"] for m in result["matches"]] == ["", "", "f"]


@pytest.mark.parametrize("query", ["", "a..x", "f()", "def", "foo.*"])
def test_query_is_a_name(query: str) -> None:
    assert "error" in GetRelevantCodeTool()({}, query)


@pytest.mark.parametrize("context", [-1, 9, True, 0.5])
def test_window_is_bounded(context: object) -> None:
    assert "error" in GetRelevantCodeTool()({"x": "pass"}, "x", context)


def test_limits_are_explicit() -> None:
    tool = GetRelevantCodeTool()
    results = tool({"x": "f()\n" * 100}, "f", 0)
    assert len(results["matches"]) == 100 and not results["truncated"]
    assert tool({"x": "f()\n" * 100, "y": "f()"}, "f", 0)["truncated"]
    assert tool({"x": "f() # " + "a" * 262144}, "f", 0)["truncated"]
    assert "error" in tool({"x": " " * (2**21)}, "f")
    assert "error" in tool({str(i): "pass" for i in range(101)}, "f")
