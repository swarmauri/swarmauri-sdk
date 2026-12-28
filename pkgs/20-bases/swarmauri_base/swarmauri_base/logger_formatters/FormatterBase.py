# swarmauri_base/logging/logger_formatters/LoggerFormatterBase.py
import logging
from abc import abstractmethod
from typing import Annotated

from pydantic import Field
from swarmauri_core.logger_formatters.IFormatter import IFormatter

from swarmauri_base._component_metadata import resource_aliases
from swarmauri_base.ComponentBase import ResourceTypes
from swarmauri_base.ObserveBase import ObserveBase


@ObserveBase.register_model()
class FormatterBase(IFormatter, ObserveBase):
    """Base implementation of a logger formatter."""

    resource: Annotated[
        str,
        resource_aliases(ResourceTypes.LOGGER_FORMATTER.value, "Formatter"),
    ] = Field(
        default=ResourceTypes.LOGGER_FORMATTER.value, frozen=True, exclude=True
    )

    format: str = "[%(name)s][%(levelname)s] %(message)s"
    date_format: str | None = None

    @abstractmethod
    def compile_formatter(self) -> logging.Formatter:
        """Create and return a logging.Formatter with the configured format."""
        return logging.Formatter(self.format, self.date_format)
