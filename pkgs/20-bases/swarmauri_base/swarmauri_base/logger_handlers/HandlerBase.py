import logging
from typing import Union

from swarmauri_core.logger_handlers.IHandler import IHandler

from swarmauri_base import FullUnion
from swarmauri_base.logger_formatters.FormatterBase import FormatterBase
from swarmauri_base.ObserveBase import ObserveBase


@ObserveBase.register_model()
class HandlerBase(IHandler, ObserveBase):
    level: int = logging.INFO
    formatter: Union[str, FullUnion[FormatterBase]] | None = None
