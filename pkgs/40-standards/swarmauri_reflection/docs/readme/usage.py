from inspect import signature
from swarmauri_reflection import get_class_hash

assert callable(get_class_hash)

print(signature(get_class_hash))
