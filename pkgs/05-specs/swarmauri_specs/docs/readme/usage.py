from swarmauri_specs.middlewares import ASGIMessage

message: ASGIMessage = {"type": "http.request", "body": b"hello"}
print(message.get("body", b"").decode())
