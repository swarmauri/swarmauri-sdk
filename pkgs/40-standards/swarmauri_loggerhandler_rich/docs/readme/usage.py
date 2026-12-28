from inspect import signature

from swarmauri_loggerhandler_rich import RichLoggingHandler

print(signature(RichLoggingHandler.compile_handler))
