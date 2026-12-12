from inspect import signature

from swarmauri_loggerhandler_http import HTTPLoggingHandler

print(signature(HTTPLoggingHandler.compile_handler))
