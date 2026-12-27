"""Exercise registration, persistence and the tool contract."""

import importlib
import json
from importlib.metadata import entry_points

import pytest

from swarmauri_tool_createindex import CreateIndexTool


pytestmark = pytest.mark.unit


def test_registration_and_serialization() -> None:
    (entry,) = entry_points(group="swarmauri.tools", name="CreateIndexTool")
    assert entry.load() is CreateIndexTool
    tool = CreateIndexTool()
    restored = CreateIndexTool.model_validate_json(tool.model_dump_json())
    assert restored.id == tool.id
    assert (restored.resource, restored.type) == ("Tool", "CreateIndexTool")
    assert [p.name for p in restored.parameters] == [
        "sources",
        "include_locals",
    ]


def test_paths_and_ranges() -> None:
    source = """raise RuntimeError()
class Queue:
    size: int
    async def pop(self):
        def unpack():
            self.ignored = 3
            return 4
        first, (*rest, last) = data
        return unpack()
"""
    result = CreateIndexTool()({"α.py": source})
    index = result["index"]
    assert list(index) == [
        "Queue",
        "Queue.size",
        "Queue.pop",
        "Queue.pop.unpack",
        "Queue.pop.first",
        "Queue.pop.rest",
        "Queue.pop.last",
    ]
    assert index["Queue.size"][0]["kind"] == "attribute"
    assert index["Queue.pop"] == [
        {
            "file": "α.py",
            "kind": "method",
            "line": 4,
            "end_line": 9,
            "async": True,
        }
    ]
    assert index["Queue.pop.unpack"][0]["kind"] == "function"
    assert json.loads(json.dumps(result)) == result


def test_redefinitions_across_handlers_and_modules() -> None:
    source = """try:
    limit = other = 1
except ValueError:
    limit = 2
else:
    limit: int = 3
finally:
    limit = 4
match mode:
    case "small":
        limit = 5
"""
    result = CreateIndexTool().call(
        {"z.py": source, "draft": "def read(", "a.py": "limit = 0"}
    )
    assert list(result["errors"]) == ["draft"]
    sites = result["index"]["limit"]
    assert [s["line"] for s in sites] == [2, 4, 6, 8, 11, 1]
    assert [s["file"] for s in sites] == ["z.py"] * 5 + ["a.py"]
    assert result["index"]["other"][0]["kind"] == "variable"


def test_omit_locals_keeps_nested_definitions_and_class_fields() -> None:
    source = """def make():
    skip = []
    class A:
        x = 0
        def m(self):
            skip = 1
    return A
"""
    result = CreateIndexTool()({"x": source}, include_locals=False)
    assert list(result["index"]) == ["make", "make.A", "make.A.x", "make.A.m"]


def test_keeps_all_methods_at_same_path() -> None:
    text = "class A:\n def m(self): ...\n async def m(self): ..."
    methods = CreateIndexTool()({"m": text})["index"]["A.m"]
    assert [site["async"] for site in methods] == [False, True]


@pytest.mark.parametrize(
    "sources",
    [
        {"": "pass"},
        {"x" * 513: ""},
        {"x": 1},
        [],
        {"x": "\ud800"},
        {str(i): "" for i in range(101)},
        {"x": " " * (2 * 1024 * 1024)},
        {"x": "a = 1\n" * 10001},
        {"x": "a" * 1025 + " = 1"},
    ],
)
def test_rejects_invalid_or_oversized_inputs(sources) -> None:
    result = CreateIndexTool()(sources)
    assert "error" in result and "index" not in result


def test_traversal_recursion_error_returns_request_error(monkeypatch) -> None:
    module = importlib.import_module(CreateIndexTool.__module__)

    def too_deep(tree, include_locals):
        raise RecursionError("simulated traversal depth")
        yield  # pragma: no cover

    monkeypatch.setattr(module, "_declarations", too_deep)
    result = CreateIndexTool()({"ok.py": "x = 1", "bad.py": "y = 2"})
    assert set(result) == {"error"}
    assert "index" not in result and "errors" not in result
    assert "ok.py" not in str(result) and "x = 1" not in str(result)


def test_empty_and_invalid_options() -> None:
    tool = CreateIndexTool()
    assert tool({}) == {"index": {}, "errors": {}}
    assert "error" in tool({"f": "pass"}, include_locals=1)
