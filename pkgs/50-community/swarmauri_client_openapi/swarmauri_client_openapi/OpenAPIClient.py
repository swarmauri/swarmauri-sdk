"""Expose explicitly named JSON operations from an OpenAPI document."""

from typing import Literal
from urllib.parse import quote
from pydantic import PrivateAttr
from swarmauri_base.clients import ClientBase
from swarmauri_base.clients.HttpServiceClientBase import HttpServiceClientBase
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_tooldefinition_default import ToolDefinition
from swarmauri_core.tools.IToolDiscovery import IToolDiscovery
from swarmauri_core.tools.IToolInvocation import IToolInvocation


@ComponentBase.register_type(ClientBase, "OpenAPIClient")
class OpenAPIClient(HttpServiceClientBase, IToolDiscovery, IToolInvocation):
    type: Literal["OpenAPIClient"] = "OpenAPIClient"
    specification: dict
    _operations: dict = PrivateAttr(default_factory=dict)

    def supports(self):
        return frozenset({"discovery", "invocation"})

    async def list_tools(self):
        operations = {}
        tools = []
        for path, route in self.specification["paths"].items():
            for method, op in route.items():
                if method not in {
                    "get",
                    "post",
                    "put",
                    "delete",
                    "patch",
                } or not op.get("operationId"):
                    continue
                name = op["operationId"]
                if name in operations:
                    raise ValueError("Duplicate operationId")
                props = {}
                required = []
                sources = {}
                for param in route.get("parameters", []) + op.get(
                    "parameters", []
                ):
                    key = param["name"]
                    if param["in"] not in {"path", "query"} or key == "body":
                        raise ValueError("Unsupported parameter")
                    props[key] = param["schema"]
                    sources[key] = param["in"]
                    if param.get("required"):
                        required.append(key)
                if "requestBody" in op:
                    body = op["requestBody"]
                    props["body"] = body["content"]["application/json"][
                        "schema"
                    ]
                    if body.get("required"):
                        required.append("body")
                schema = {
                    "type": "object",
                    "properties": props,
                    "required": required,
                    "additionalProperties": False,
                }
                if "components" in self.specification:
                    schema["components"] = self.specification["components"]
                tools.append(
                    ToolDefinition(name, name, op.get("summary", ""), schema)
                )
                operations[name] = (method, path, sources, required)
        self._operations = operations
        return tools

    async def call_tool(self, reference, arguments):
        method, path, sources, required = self._operations[reference]
        if set(required) - arguments.keys():
            raise ValueError("Missing parameter")
        query = {}
        for key, source in sources.items():
            if source == "path":
                value = str(arguments[key])
                if value in {".", ".."}:
                    raise ValueError("Invalid path")
                path = path.replace("{" + key + "}", quote(value, safe=""))
            elif key in arguments:
                query[key] = arguments[key]
        data = {"json": arguments["body"]} if "body" in arguments else {}
        return await self.request(method.upper(), path, params=query, **data)
