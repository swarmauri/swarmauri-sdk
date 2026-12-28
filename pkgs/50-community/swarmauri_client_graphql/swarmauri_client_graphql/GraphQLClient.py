"""Build variable-bound GraphQL operations from introspection."""

from typing import Literal
from pydantic import PrivateAttr
from graphql import (
    get_introspection_query,
    build_client_schema,
    is_non_null_type,
    is_list_type,
    is_enum_type,
    is_input_object_type,
    is_leaf_type,
    get_named_type,
    Undefined,
)
from swarmauri_base.clients import ClientBase
from swarmauri_base.clients.HttpServiceClientBase import HttpServiceClientBase
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_tooldefinition_default import ToolDefinition
from swarmauri_core.tools.IToolDiscovery import IToolDiscovery
from swarmauri_core.tools.IToolInvocation import IToolInvocation


def _schema(t, seen=()):
    if not is_non_null_type(t):
        return {"anyOf": [_inner(t, seen), {"type": "null"}]}
    return _inner(t.of_type, seen)


def _fields(fields, seen=()):
    return {
        "type": "object",
        "properties": {k: _schema(v.type, seen) for k, v in fields.items()},
        "additionalProperties": False,
        "required": [
            k
            for k, v in fields.items()
            if is_non_null_type(v.type) and v.default_value is Undefined
        ],
    }


def _inner(t, seen):
    if is_list_type(t):
        return {"type": "array", "items": _schema(t.of_type, seen)}
    if is_enum_type(t):
        return {"enum": list(t.values)}
    if is_input_object_type(t):
        return (
            {"type": "object"}
            if t.name in seen
            else _fields(t.fields, (*seen, t.name))
        )
    scalar = {
        "Int": "integer",
        "Float": "number",
        "String": "string",
        "Boolean": "boolean",
        "ID": ["string", "integer"],
    }.get(t.name)
    return {"type": scalar} if scalar else {}


@ComponentBase.register_type(ClientBase, "GraphQLClient")
class GraphQLClient(HttpServiceClientBase, IToolDiscovery, IToolInvocation):
    type: Literal["GraphQLClient"] = "GraphQLClient"
    path: str = "/graphql"
    include_mutations: bool = False
    _queries: dict = PrivateAttr(default_factory=dict)

    def supports(self):
        return frozenset({"discovery", "invocation"})

    async def execute(self, query, variables=None):
        result = await self.request(
            "POST",
            self.path,
            json={"query": query, "variables": variables or {}},
        )
        if result.get("errors"):
            raise RuntimeError(result["errors"])
        return result["data"]

    async def list_tools(self):
        schema = build_client_schema(
            await self.execute(get_introspection_query())
        )
        tools = []
        queries = {}
        roots = [("query", schema.query_type)]
        if self.include_mutations:
            roots.append(("mutation", schema.mutation_type))
        for operation, root in roots:
            if root is None:
                continue
            for name, field in root.fields.items():
                declarations = ",".join(
                    f"${k}:{a.type}" for k, a in field.args.items()
                )
                args = ",".join(f"{k}:${k}" for k in field.args)
                if args:
                    declarations = f"({declarations})"
                    args = f"({args})"
                target = get_named_type(field.type)
                selection = ""
                if not is_leaf_type(target):
                    leaves = [
                        k
                        for k, v in getattr(target, "fields", {}).items()
                        if is_leaf_type(get_named_type(v.type))
                        and not v.args
                        and not v.deprecation_reason
                    ]
                    selection = "{__typename " + " ".join(leaves) + "}"
                ref = f"{operation}_{name}"
                queries[ref] = (
                    f"{operation}{declarations}{{{name}{args}{selection}}}"
                )
                tools.append(
                    ToolDefinition(
                        ref, ref, field.description or "", _fields(field.args)
                    )
                )
        self._queries = queries
        return tools

    async def call_tool(self, reference, arguments):
        return await self.execute(self._queries[reference], arguments)
