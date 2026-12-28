from inspect import signature

from swarmauri_loggerhandler_https import HTTPSLoggingHandler

print(signature(HTTPSLoggingHandler.compile_handler))
