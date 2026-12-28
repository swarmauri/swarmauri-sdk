import logging
from typing import Annotated, Union

from pydantic import Field
from swarmauri_core.logger_handlers.IHandler import IHandler

from swarmauri_base import FullUnion
from swarmauri_base._component_metadata import resource_aliases
from swarmauri_base.ComponentBase import ResourceTypes
from swarmauri_base.logger_formatters.FormatterBase import FormatterBase
from swarmauri_base.ObserveBase import ObserveBase


@ObserveBase.register_model()
class HandlerBase(IHandler, ObserveBase):
    resource: Annotated[
        str, resource_aliases(ResourceTypes.LOGGER_HANDLER.value, "Handler")
    ] = Field(
        default=ResourceTypes.LOGGER_HANDLER.value, frozen=True, exclude=True
    )
    level: int = logging.INFO
    formatter: Union[str, FullUnion[FormatterBase]] | None = None
