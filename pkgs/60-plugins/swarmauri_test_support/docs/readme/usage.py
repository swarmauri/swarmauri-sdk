from inspect import signature
from swarmauri_test_support import timeout

assert callable(timeout)

print(signature(timeout))
