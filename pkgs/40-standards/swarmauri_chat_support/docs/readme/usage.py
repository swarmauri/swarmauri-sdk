from inspect import signature
from swarmauri_chat_support import format_messages

assert callable(format_messages)

print(signature(format_messages))
