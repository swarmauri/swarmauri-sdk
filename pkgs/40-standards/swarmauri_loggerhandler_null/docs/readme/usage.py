from inspect import signature

from swarmauri_loggerhandler_null import NullLoggingHandler

print(signature(NullLoggingHandler.compile_handler))
