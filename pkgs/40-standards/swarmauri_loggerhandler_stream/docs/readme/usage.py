from inspect import signature

from swarmauri_loggerhandler_stream import StreamLoggingHandler

print(signature(StreamLoggingHandler.compile_handler))
