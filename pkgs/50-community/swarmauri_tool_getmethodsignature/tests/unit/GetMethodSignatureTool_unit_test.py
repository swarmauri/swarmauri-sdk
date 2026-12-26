import sys

import pytest

from swarmauri_tool_getmethodsignature.GetMethodSignatureTool import (
    GetMethodSignatureTool,
)


@pytest.mark.unit
def test_ubc_resource():
    tool = GetMethodSignatureTool()
    assert tool.resource == "Tool"


@pytest.mark.unit
def test_ubc_type():
    assert GetMethodSignatureTool().type == "GetMethodSignatureTool"


@pytest.mark.unit
def test_initialization():
    tool = GetMethodSignatureTool()
    assert isinstance(tool.id, str)


@pytest.mark.unit
def test_serialization():
    tool = GetMethodSignatureTool()
    assert (
        tool.id
        == GetMethodSignatureTool.model_validate_json(
            tool.model_dump_json()
        ).id
    )


@pytest.mark.unit
def test_call_extracts_signature():
    tool = GetMethodSignatureTool()
    src = "def add(a: int, b: int = 0) -> int:\n    return a + b\n"
    result = tool(source=src, method_name="add")
    assert result["name"] == "add"
    assert result["return_type"] == "int"
    assert result["is_async"] is False
    assert len(result["parameters"]) == 2
    assert result["parameters"][0]["name"] == "a"
    assert result["parameters"][1]["name"] == "b"
    assert result["parameters"][1]["default"] is not None


@pytest.mark.unit
def test_call_method_not_found():
    tool = GetMethodSignatureTool()
    result = tool(source="def f():\n    pass\n", method_name="missing")
    assert "error" in result


@pytest.mark.unit
def test_call_handles_overloads():
    tool = GetMethodSignatureTool()
    src = (
        "def f(x: int) -> int:\n"
        "    return x\n"
        "def f(x: str) -> str:\n"
        "    return x\n"
    )
    result = tool(source=src, method_name="f")
    assert "overloads" in result
    assert len(result["overloads"]) == 2


@pytest.mark.unit
def test_call_no_return_annotation():
    tool = GetMethodSignatureTool()
    result = tool(source="def f(x):\n    pass\n", method_name="f")
    assert result["return_type"] is None


@pytest.mark.unit
def test_call_async_function():
    tool = GetMethodSignatureTool()
    src = "async def f(x: int) -> int:\n    return x\n"
    result = tool(source=src, method_name="f")
    assert result["is_async"] is True


@pytest.mark.unit
def test_call_invalid_source():
    tool = GetMethodSignatureTool()
    result = tool(source="def f(:\n", method_name="f")
    assert "error" in result


@pytest.mark.unit
def test_call_var_args():
    tool = GetMethodSignatureTool()
    src = "def f(a, *args, **kwargs):\n    pass\n"
    result = tool(source=src, method_name="f")
    names = [p["name"] for p in result["parameters"]]
    assert names == ["a", "args", "kwargs"]
    assert result["return_type"] is None


@pytest.mark.unit
def test_call_posonly_args():
    tool = GetMethodSignatureTool()
    src = "def f(x, /, y):\n    pass\n"
    result = tool(source=src, method_name="f")
    names = [p["name"] for p in result["parameters"]]
    assert names == ["x", "y"]


@pytest.mark.unit
def test_call_kwonly_args():
    tool = GetMethodSignatureTool()
    src = "def f(*, x, y=10):\n    pass\n"
    result = tool(source=src, method_name="f")
    params = {p["name"]: p for p in result["parameters"]}
    assert params["x"]["default"] is None
    assert params["y"]["default"] == "10"


@pytest.mark.unit
def test_call_class_method():
    tool = GetMethodSignatureTool()
    src = (
        "class Foo:\n    def method(self, a: int) -> int:\n        return a\n"
    )
    result = tool(source=src, method_name="method")
    names = [p["name"] for p in result["parameters"]]
    assert names == ["self", "a"]
    assert result["return_type"] == "int"


@pytest.mark.unit
def test_call_complex_default():
    tool = GetMethodSignatureTool()
    src = "def f(x=[1, 2, 3]):\n    pass\n"
    result = tool(source=src, method_name="f")
    param = result["parameters"][0]
    assert param["name"] == "x"
    assert param["default"] is not None


@pytest.mark.unit
def test_qualified_methods_keep_only_their_own_overloads() -> None:
    source = """
class Left:
    def read(self, x: int): ...
    def read(self, x: str): ...
class Right:
    class Inner:
        async def read(self, key): ...
"""
    tool = GetMethodSignatureTool()
    error = tool(source, "read")["error"]
    assert "Left.read" in error and "Right.Inner.read" in error
    left = tool(source, "Left.read")
    assert [item["signature"] for item in left["overloads"]] == [
        "def read(self, x: int)",
        "def read(self, x: str)",
    ]
    assert tool(source, "Right.Inner.read")["is_async"] is True
    assert "error" in tool(source, "Inner.read")


@pytest.mark.unit
def test_module_function_and_nested_functions() -> None:
    source = """
def run(): ...
def outer():
    if enabled:
        def run(arg): ...
    async def inner():
        def run(other): ...
"""
    tool = GetMethodSignatureTool()
    assert tool(source, "run")["signature"] == "def run()"
    assert tool(source, "outer.run")["signature"] == "def run(arg)"
    assert tool(source, "outer.inner.run")["signature"] == "def run(other)"
    assert tool(source, "inner")["is_async"] is True


@pytest.mark.unit
def test_redefined_parent_does_not_create_false_overloads() -> None:
    source = """
class A:
    def run(self): ...
class A:
    def run(self, data): ...
"""
    tool = GetMethodSignatureTool()
    assert "error" in tool(source, "A.run")
    assert "error" in tool(source, "run")


@pytest.mark.unit
def test_qualified_parameter_kinds() -> None:
    source = "class A:\n    def f(self, /, x=1, *args, y, **kwargs): ..."
    params = GetMethodSignatureTool()(source, "A.f")["parameters"]
    assert [p["kind"] for p in params] == [
        "POSITIONAL_ONLY",
        "POSITIONAL_OR_KEYWORD",
        "VAR_POSITIONAL",
        "KEYWORD_ONLY",
        "VAR_KEYWORD",
    ]


@pytest.mark.unit
@pytest.mark.skipif(
    sys.version_info < (3, 12), reason="PEP 695 requires Python 3.12"
)
def test_qualified_generic_method() -> None:
    source = "class A:\n    def first[T](self, items: list[T]) -> T: ..."
    result = GetMethodSignatureTool()(source, "A.first")
    assert result["signature"] == "def first[T](self, items: list[T]) -> T"


@pytest.mark.unit
def test_source_checkout_uses_the_package_version() -> None:
    import runpy
    import tomllib
    from importlib.metadata import PackageNotFoundError
    from pathlib import Path
    from unittest.mock import patch

    import swarmauri_tool_getmethodsignature as package

    with (Path(package.__file__).resolve().parents[1] / "pyproject.toml").open(
        "rb"
    ) as f:
        expected = tomllib.load(f)["project"]["version"]
    with patch("importlib.metadata.version", side_effect=PackageNotFoundError):
        source = runpy.run_module(f"{package.__name__}.__init__")
    assert source["__version__"] == expected
