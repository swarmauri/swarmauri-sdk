"""Serve the same operations over local MCP stdio."""

from pathlib import Path
from typing import Any
from mcp.server.fastmcp import FastMCP
from .service import OPERATIONS, invoke


def build_server(root: Path):
    root = root.resolve(strict=True)
    server = FastMCP("repo-review")

    def register(name, fn):
        model = fn.__annotations__["request"]

        def operation(request: model) -> dict[str, Any]:
            try:
                return invoke(root, name, request.model_dump(mode="json"))
            except Exception as error:
                raise ValueError(
                    f"Review failed ({type(error).__name__}). Check inputs."
                ) from None

        server.tool(name=name, description=fn.__doc__)(operation)

    for name, fn in OPERATIONS.items():
        register(name, fn)
    return server


def main():
    build_server(Path.cwd()).run(transport="stdio")


if __name__ == "__main__":
    main()
