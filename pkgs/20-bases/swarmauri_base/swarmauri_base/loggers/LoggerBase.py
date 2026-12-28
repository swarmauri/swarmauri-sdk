import logging
from typing import Any

from pydantic import Field
from swarmauri_core.loggers.ILogger import ILogger

from swarmauri_base import FullUnion
from swarmauri_base.logger_handlers.HandlerBase import HandlerBase
from swarmauri_base.ObserveBase import ObserveBase


@ObserveBase.register_model()
class LoggerBase(ILogger, ObserveBase):
    """Shared logger configuration and delegation to a compiled logger."""

    resource: str = Field(default="Logger", exclude=True)

    name: str = __name__
    handlers: list[FullUnion[HandlerBase]] = []
    default_level: int = logging.INFO
    default_format: str = "[%(name)s][%(levelname)s] %(message)s"
    logger: Any | None = Field(exclude=True, default=None)

    def model_post_init(self, *args, **kwargs):
        """Initialize the LoggerBase instance.

        This method initializes the logger by compiling a logging.Logger
        instance with the configured name and handlers.

        Parameters
        ----------
        *args : any
            Positional arguments.
        **kwargs : any
            Keyword arguments.
        """
        self.logger = self.compile_logger(logger_name=self.name)

    def set_level(self, level: int = 20) -> None:
        self.default_level = level
        self.compile_logger(logger_name=self.name)

    def set_format(
        self, format_string: str = "[%(name)s][%(levelname)s] %(message)s"
    ) -> None:
        self.default_format = format_string
        self.compile_logger(logger_name=self.name)

    def debug(self, *args, **kwargs) -> None:
        """Log a debug message.

        Parameters
        ----------
        *args : any
            Positional arguments for the log message.
        **kwargs : any
            Keyword arguments for the log message.
        """
        self.logger.debug(*args, **kwargs)

    def info(self, *args, **kwargs) -> None:
        """Log an info message.

        Parameters
        ----------
        *args : any
            Positional arguments for the log message.
        **kwargs : any
            Keyword arguments for the log message.
        """
        self.logger.info(*args, **kwargs)

    def warning(self, *args, **kwargs) -> None:
        """Log a warning message.

        Parameters
        ----------
        *args : any
            Positional arguments for the log message.
        **kwargs : any
            Keyword arguments for the log message.
        """
        self.logger.warning(*args, **kwargs)

    def error(self, *args, **kwargs) -> None:
        """Log an error message.

        Parameters
        ----------
        *args : any
            Positional arguments for the log message.
        **kwargs : any
            Keyword arguments for the log message.
        """
        self.logger.error(*args, **kwargs)

    def critical(self, *args, **kwargs) -> None:
        """Log a critical message.

        Parameters
        ----------
        *args : any
            Positional arguments for the log message.
        **kwargs : any
            Keyword arguments for the log message.
        """
        self.logger.critical(*args, **kwargs)

    def exception(self, *args, **kwargs) -> None:
        """Log an exception traceback along with an error message.

        Parameters
        ----------
        *args : any
            Positional arguments for the log message.
        **kwargs : any
            Keyword arguments for the log message.
        """
        self.logger.exception(*args, **kwargs)

    def log(self, level: int, *args, **kwargs) -> None:
        """Log a message with a custom numeric level.

        Parameters
        ----------
        level : int
            The numeric logging level.
        *args : any
            Positional arguments for the log message.
        **kwargs : any
            Keyword arguments for the log message.
        """
        self.logger.log(level, *args, **kwargs)
