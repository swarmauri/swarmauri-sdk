from inspect import signature

from swarmauri_loggerhandler_email import EmailLoggingHandler

print(signature(EmailLoggingHandler.compile_handler))
