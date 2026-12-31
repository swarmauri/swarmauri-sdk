from inspect import signature
from swarmauri_tests_support import timeout

assert callable(timeout)

print(signature(timeout))
