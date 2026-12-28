"""Protect the two public registry roots and their shared wire fields."""

import logging

import pytest

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.DynamicBase import DynamicBase
from swarmauri_base.LoggerMixin import LoggerMixin
from swarmauri_base.ObserveBase import ObserveBase
from swarmauri_base.ServiceMixin import ServiceMixin
from swarmauri_base._component_metadata import _ComponentMetadata
from swarmauri_base.logger_formatters.FormatterBase import FormatterBase
from swarmauri_base.logger_handlers.HandlerBase import HandlerBase
from swarmauri_base.loggers.LoggerBase import LoggerBase
from swarmauri_core.logger_formatters.IFormatter import IFormatter
from swarmauri_core.logger_handlers.IHandler import IHandler


@pytest.mark.unit
@pytest.mark.parametrize(
    "model", [ComponentBase, ObserveBase, FormatterBase, HandlerBase]
)
def test_legacy_metadata(model):
    """Check the pre-migration payload before testing current round trips."""
    payload = {
        "id": "legacy",
        "type": model.__name__,
        "name": "sink",
        "members": ["team"],
        "owners": ["ops"],
        "host": "local",
        "version": "0.1.0",
    }
    if model is ComponentBase:
        payload.update(logger=None, resource="ComponentBase")
    if model is FormatterBase:
        payload.update(format="%(message)s", date_format=None)
    if model is HandlerBase:
        payload.update(level=logging.INFO, formatter=None)
    obj = model.model_validate(payload)
    assert obj.model_dump(mode="json") == payload
    assert model.model_validate_json(obj.model_dump_json()) == obj
    assert model.model_validate_yaml(obj.model_dump_yaml()) == obj
    assert model.model_validate_toml(obj.model_dump_toml()) == obj
    assert model.__mro__.count(_ComponentMetadata) == 1
    assert model.__mro__.count(ServiceMixin) == 1
    assert DynamicBase._registry[model.__name__]["model_cls"] is model


@pytest.mark.unit
def test_logger_does_not_construct_another_logger(monkeypatch):
    """Exercise actual formatting and both handler configuration paths."""
    monkeypatch.setitem(
        logging.Logger.manager.loggerDict,
        "observer",
        logging.Logger("observer"),
    )
    fmt = FormatterBase(format="%(message)s")
    assert isinstance(fmt, IFormatter)
    handler = HandlerBase(formatter=fmt)
    assert isinstance(handler, IHandler)
    logger = LoggerBase(name="observer", handlers=[handler])
    monkeypatch.setattr(ComponentBase, "default_logger", logger)
    assert ComponentBase().logger is logger
    assert len(logger.logger.handlers) == 1
    record = logging.makeLogRecord({"msg": "ready"})
    assert logger.logger.handlers[0].format(record) == "ready"
    assert (
        HandlerBase(formatter="%(message)s").compile_handler().format(record)
        == "ready"
    )
    assert not issubclass(ObserveBase, LoggerMixin)
    assert not issubclass(ComponentBase, ObserveBase)
    assert not issubclass(ObserveBase, ComponentBase)
    assert "_ComponentMetadata" not in DynamicBase._registry
    assert "_Identity" not in DynamicBase._registry
    assert DynamicBase._registry["ServiceMixin"]["mixin"]
    assert ComponentBase().id != ObserveBase().id
