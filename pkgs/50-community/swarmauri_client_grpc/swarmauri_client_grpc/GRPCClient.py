"""Adapt protobuf service descriptors on a borrowed grpc.aio channel."""

from typing import Literal
from pydantic import PrivateAttr
from google.protobuf.json_format import MessageToDict, ParseDict
from google.protobuf.message_factory import GetMessageClass
from swarmauri_base.clients import ClientBase
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_tooldefinition_default import ToolDefinition
from swarmauri_core.tools.IToolDiscovery import IToolDiscovery
from swarmauri_core.tools.IToolInvocation import IToolInvocation


def _schema(message, seen=()):
    if message.full_name in seen:
        return {"type": "object"}
    props = {}
    for field in message.fields:
        if field.message_type and field.message_type.GetOptions().map_entry:
            props[field.json_name] = {"type": "object"}
            continue
        if field.message_type:
            prop = _schema(field.message_type, (*seen, message.full_name))
        elif field.enum_type:
            prop = {"enum": list(field.enum_type.values_by_name)}
        elif field.type == field.TYPE_BOOL:
            prop = {"type": "boolean"}
        elif field.type in (field.TYPE_STRING, field.TYPE_BYTES):
            prop = {"type": "string"}
        elif field.type in (field.TYPE_FLOAT, field.TYPE_DOUBLE):
            prop = {"type": "number"}
        else:
            prop = {"type": ["integer", "string"]}
        props[field.json_name] = (
            {"type": "array", "items": prop}
            if (
                field.is_repeated
                if hasattr(field, "is_repeated")
                else field.label == field.LABEL_REPEATED
            )
            else prop
        )
    return {
        "type": "object",
        "properties": props,
        "additionalProperties": False,
    }


@ComponentBase.register_type(ClientBase, "GRPCClient")
class GRPCClient(ClientBase, IToolDiscovery, IToolInvocation):
    type: Literal["GRPCClient"] = "GRPCClient"
    timeout: float = 30
    _methods: dict = PrivateAttr(default_factory=dict)
    _channel: object = PrivateAttr()

    def __init__(self, *, channel, services, **options):
        super().__init__(**options)
        self._channel = channel
        self._methods = {
            f"/{s.full_name}/{m.name}": m
            for s in services
            for m in s.methods
            if not m.client_streaming and not m.server_streaming
        }

    def supports(self):
        return frozenset({"discovery", "invocation"})

    async def list_tools(self):
        return [
            ToolDefinition(m.full_name, ref, m.name, _schema(m.input_type))
            for ref, m in self._methods.items()
        ]

    async def call_tool(self, reference, arguments):
        method = self._methods[reference]
        request = ParseDict(arguments, GetMessageClass(method.input_type)())
        rpc = self._channel.unary_unary(
            reference,
            request_serializer=lambda m: m.SerializeToString(),
            response_deserializer=GetMessageClass(
                method.output_type
            ).FromString,
        )
        return MessageToDict(await rpc(request, timeout=self.timeout))
