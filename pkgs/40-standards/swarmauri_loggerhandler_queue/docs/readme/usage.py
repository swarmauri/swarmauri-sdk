from inspect import signature

from swarmauri_loggerhandler_queue import QueueLoggingHandler

print(signature(QueueLoggingHandler.compile_handler))
