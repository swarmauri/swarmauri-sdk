import logging

from swarmauri_base import register_type
from swarmauri_base.loggers.LoggerBase import LoggerBase


@register_type()
class Logger(LoggerBase):
    """Concrete implementation of LoggerBase"""

    def compile_logger(self, logger_name: str = __name__) -> logging.Logger:
        logger = logging.getLogger(logger_name)
        logger.setLevel(self.default_level)

        # Clear existing handlers to avoid stale configurations
        logger.handlers.clear()

        if self.handlers:
            for handler_model in self.handlers:
                handler = handler_model.compile_handler()
                handler.setLevel(self.default_level)
                logger.addHandler(handler)
        else:
            default_handler = logging.StreamHandler()
            default_handler.setLevel(self.default_level)
            default_handler.setFormatter(
                logging.Formatter(self.default_format)
            )
            logger.addHandler(default_handler)

        logger.propagate = False
        return logger
