"""Protect component and observer registries and wire fields."""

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
from swarmauri_core.loggers.ILogger import ILogger


@DynamicBase.register_model()
class TestMetadataFormatter(FormatterBase):
    __test__ = False

    def compile_formatter(self):
        return super().compile_formatter()


@DynamicBase.register_model()
class TestMetadataHandler(HandlerBase):
    __test__ = False

    def compile_handler(self):
        return logging.StreamHandler()


@pytest.mark.unit
@pytest.mark.parametrize(
    "model",
    [ComponentBase, ObserveBase, TestMetadataFormatter, TestMetadataHandler],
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
    if model is TestMetadataFormatter:
        payload.update(format="%(message)s", date_format=None)
    if model is TestMetadataHandler:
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
def test_observer_family_contracts():
    import inspect

    for model in (FormatterBase, HandlerBase, LoggerBase):
        assert inspect.isabstract(model)
    assert issubclass(FormatterBase, IFormatter)
    assert issubclass(HandlerBase, IHandler)
    assert issubclass(LoggerBase, ILogger)
    assert issubclass(ComponentBase, LoggerMixin)
    assert not issubclass(ComponentBase, ObserveBase)
    for model in (ObserveBase, FormatterBase, HandlerBase, LoggerBase):
        assert not issubclass(model, (ComponentBase, LoggerMixin))
        assert model.__mro__.count(ObserveBase) == 1
        assert model.__mro__.count(DynamicBase) == 1
        assert model.__mro__.count(_ComponentMetadata) == 1
        assert DynamicBase._registry[model.__name__]["model_cls"] is model
    assert "_ComponentMetadata" not in DynamicBase._registry
    assert "id" in ServiceMixin.__annotations__
    assert ServiceMixin().id != ServiceMixin().id
    assert "_Identity" not in DynamicBase._registry
    assert DynamicBase._registry["ServiceMixin"]["mixin"]
    assert ComponentBase().id != ObserveBase().id
