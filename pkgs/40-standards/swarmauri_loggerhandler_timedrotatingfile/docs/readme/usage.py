from inspect import signature

from swarmauri_loggerhandler_timedrotatingfile import (
    TimedRotatingFileLoggingHandler,
)

print(signature(TimedRotatingFileLoggingHandler.compile_handler))
