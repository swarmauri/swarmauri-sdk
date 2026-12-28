"""Mixin providing configurable loggers for models."""

from typing import Annotated, Any, ClassVar

from pydantic import BaseModel, BeforeValidator, ConfigDict, TypeAdapter

from swarmauri_base import FullUnion
from swarmauri_base.DynamicBase import DynamicBase
from swarmauri_core.loggers.ILogger import ILogger


def _validate_logger(value: Any) -> ILogger:
    # Observers are components themselves. Resolve the current set of
    # registered logger implementations only when a logger is supplied.
    from swarmauri_base.loggers.LoggerBase import LoggerBase

    return TypeAdapter(FullUnion[LoggerBase]).validate_python(value)


@DynamicBase.register_model(mixin=True)
class LoggerMixin(BaseModel):
    """Provide logger configuration fields to derived models."""

    default_logger: ClassVar[ILogger | None] = None
    logger: Annotated[Any, BeforeValidator(_validate_logger)] | None = None

    model_config = ConfigDict(arbitrary_types_allowed=True)

    def model_post_init(self, logger: ILogger | None = None) -> None:
        """Assign a logger instance after model initialization."""

        # Frozen components can only initialize this inherited field here.
        if self.logger is None and (logger or self.default_logger) is not None:
            object.__setattr__(self, "logger", logger or self.default_logger)
