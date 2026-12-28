from swarmauri_invocationendpoint_default.codec import (
    decode_request,
    encode_request,
)
from swarmauri_core.invocations import InvocationRequest
from swarmauri_core.permissions import Permission

request = InvocationRequest(
    "call-1",
    "read-edge",
    "task",
    "read",
    Permission("read", "brief", "studio"),
    {"resource": "brief"},
)
assert decode_request(encode_request(request)) == request
