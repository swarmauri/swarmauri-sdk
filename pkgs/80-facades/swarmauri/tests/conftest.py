"""Keep dynamic registrations local to each test."""

import pytest
from swarmauri.plugin_citizenship_registry import PluginCitizenshipRegistry


@pytest.fixture(autouse=True)
def isolate_third_class_registry(monkeypatch):
    monkeypatch.setattr(
        PluginCitizenshipRegistry,
        "THIRD_CLASS_REGISTRY",
        PluginCitizenshipRegistry.THIRD_CLASS_REGISTRY.copy(),
    )
