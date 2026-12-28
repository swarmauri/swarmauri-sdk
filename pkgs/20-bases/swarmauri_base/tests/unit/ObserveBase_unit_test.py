"""Unit tests for ``ObserveBase`` registration and serialization."""

import inspect
import runpy

import pytest

from swarmauri_base.DynamicBase import DynamicBase
from swarmauri_base.ObserveBase import ObserveBase


@DynamicBase.register_type()
class CustomObserver(ObserveBase):
    """Concrete observer used in tests."""


@pytest.mark.unit
def test_observe_base_registers_before_subtypes(monkeypatch):
    """Load the base alone so CustomObserver cannot create its namespace."""
    monkeypatch.setattr(DynamicBase, "_registry", {})
    base = runpy.run_path(inspect.getfile(ObserveBase))["ObserveBase"]
    entry = DynamicBase._registry["ObserveBase"]
    assert entry["model_cls"] is base
    assert not entry["mixin"]
    assert entry["subtypes"] == {}


@pytest.mark.unit
def test_observe_base_registration_and_defaults():
    """Check registration and default values."""
    obs = CustomObserver()
    assert obs.type == "CustomObserver"
    reg = DynamicBase._registry["ObserveBase"]["subtypes"]
    assert reg["CustomObserver"] is CustomObserver


@pytest.mark.unit
def test_observer_toml_round_trip():
    """Preserve observer type, identity, and metadata through TOML."""
    observer = CustomObserver(name="metrics", owners=["ops"])

    restored = CustomObserver.model_validate_toml(observer.model_dump_toml())

    assert restored == observer
