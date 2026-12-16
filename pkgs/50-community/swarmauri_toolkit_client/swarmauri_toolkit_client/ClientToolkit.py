import asyncio
import re
from hashlib import sha256
from typing import Literal, Any
from pydantic import PrivateAttr
from jsonschema import validators
from referencing import Registry
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.toolkits.ToolkitBase import ToolkitBase
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_base.tools.ParameterBase import ParameterBase
from swarmauri_core.tools.IToolSchema import IToolSchema
from swarmauri_core.tools.discovery import ToolDefinition


def _agent_name(remote_name: str) -> str:
    if re.fullmatch(r"[A-Za-z0-9_-]{1,64}", remote_name):
        return remote_name
    prefix = re.sub(r"[^A-Za-z0-9_-]", "_", remote_name)[:47]
    digest = sha256(remote_name.encode()).hexdigest()[:16]
    return f"{prefix}_{digest}"


def _parameters(tool: ToolDefinition) -> list[ParameterBase]:
    """Project simple fields for converters that use Swarmauri parameters."""
    schema = tool.input_schema
    required = set(schema.get("required", []))
    parameters = []
    for name, prop in schema.get("properties", {}).items():
        prop = prop if isinstance(prop, dict) else {}
        prop_type = prop.get("type")
        enum = prop.get("enum")
        items = prop.get("items")
        parameters.append(
            ParameterBase(
                name=name,
                description=prop.get("description", ""),
                required=name in required,
                input_type=prop_type
                if isinstance(prop_type, str)
                else "string",
                enum=enum
                if enum and all(isinstance(value, str) for value in enum)
                else None,
                items={
                    key: value
                    for key, value in items.items()
                    if isinstance(value, str)
                }
                if isinstance(items, dict)
                else None,
            )
        )
    return parameters


def validate(schema, value):
    # Resolve local definitions only. Reject remote schema URLs.
    validator = validators.validator_for(schema)
    validator.check_schema(schema)
    validator(schema, registry=Registry()).validate(value)


@ComponentBase.register_type(ToolBase, "ClientTool")
class ClientTool(ToolBase, IToolSchema):
    type: Literal["ClientTool"] = "ClientTool"
    remote_name: str
    input_schema: dict[str, Any]
    output_schema: dict[str, Any] | None = None
    _client: Any = PrivateAttr(None)
    _reference: str = PrivateAttr("")
    _portal: Any = PrivateAttr(None)

    def get_input_schema(self):
        return self.input_schema

    def get_output_schema(self):
        return self.output_schema

    async def _invoke(self, arguments):
        if self._client is None:
            raise RuntimeError("Detached tool")
        validate(self.input_schema, arguments)
        result = await self._client.call_tool(self._reference, arguments)
        if self.output_schema is not None:
            if not isinstance(result, dict) or not result.get("isError"):
                validate(
                    self.output_schema,
                    result.get("structuredContent", result)
                    if isinstance(result, dict)
                    else result,
                )
        return result

    async def acall(self, /, **arguments):
        if self._portal:
            return await asyncio.wrap_future(
                self._portal.start_task_soon(self._invoke, arguments)
            )
        return await self._invoke(arguments)

    def __call__(self, /, **arguments):
        if self._portal:
            return self._portal.call(self._invoke, arguments)
        try:
            asyncio.get_running_loop()
        except RuntimeError:
            return asyncio.run(self._invoke(arguments))
        raise RuntimeError("Use await tool.acall() inside an event loop")


@ComponentBase.register_type(ToolkitBase, "ClientToolkit")
class ClientToolkit(ToolkitBase):
    type: Literal["ClientToolkit"] = "ClientToolkit"
    namespace: str = ""
    _portal: Any = PrivateAttr(None)
    _client: Any = PrivateAttr(None)
    _allowed: frozenset[str] | None = PrivateAttr(None)

    def __init__(self, *, client=None, allowed_tools=None, **data):
        super().__init__(**data)
        self._client = client
        if isinstance(allowed_tools, str):
            raise TypeError("Expected a collection of names")
        self._allowed = (
            None if allowed_tools is None else frozenset(allowed_tools)
        )

    def _install(self, definitions, tool_class=ClientTool, portal=None):
        catalog = {}
        for item in definitions:
            if self._allowed is not None and item.name not in self._allowed:
                continue
            alias = _agent_name(self.namespace + item.name)
            if alias in catalog:
                raise ValueError(f"Duplicate tool name: {alias!r}")
            tool = tool_class(
                name=alias,
                remote_name=item.name,
                description=item.description,
                parameters=_parameters(item),
                input_schema=item.input_schema,
                output_schema=item.output_schema,
            )
            tool._client = self._client
            tool._reference = item.reference
            tool._portal = portal
            catalog[alias] = tool
        missing = set(self._allowed or ()) - {
            t.remote_name for t in catalog.values()
        }
        if missing:
            raise ValueError(
                f"{self.type.removesuffix('Toolkit')} tools not found: "
                f"{', '.join(sorted(missing))}"
            )
        for previous in self.tools.values():
            if isinstance(previous, ClientTool):
                previous._client = None
        self.tools = catalog

    async def discover(self):
        self._install(await self._client.list_tools())

    refresh = discover
