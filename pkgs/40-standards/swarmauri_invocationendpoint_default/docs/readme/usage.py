from swarmauri_invocationendpoint_default.codec import (
    decode_request,
    encode_request,
)
from swarmauri_base.invocations import InvocationRequest
from swarmauri_base.permissions import Permission

request = InvocationRequest(
    "call-1",
    "read-edge",
    "task",
    "read",
    Permission("read", "brief", "studio"),
    {"resource": "brief"},
)
assert decode_request(encode_request(request)) == request
