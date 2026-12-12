from inspect import signature

from swarmauri_loggerhandler_syslog import SysLogLoggingHandler

print(signature(SysLogLoggingHandler.compile_handler))
