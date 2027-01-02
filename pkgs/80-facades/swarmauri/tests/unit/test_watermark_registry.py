import pytest
from swarmauri.interface_registry import InterfaceRegistry
from swarmauri.plugin_citizenship_registry import PluginCitizenshipRegistry
from swarmauri_base.watermarks import WatermarkBase, WatermarkEmbedderBase


@pytest.mark.unit
def test_watermark_registration():
    assert (
        InterfaceRegistry.get_interface_for_resource("swarmauri.watermarks")
        is WatermarkEmbedderBase
    )
    registry = PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY
    assert (
        registry["swarmauri.watermarks.HybridWatermark"]
        == "swarmauri_watermark_hybrid.HybridWatermark"
    )
    assert (
        registry["swarmauri.watermarks.NeuralWatermark"]
        == "swarmauri_watermark_neural.NeuralWatermark"
    )
    assert (
        registry["swarmauri.measurements.WatermarkMeasurement"]
        == "swarmauri_measurement_watermark.WatermarkMeasurement"
    )
    assert issubclass(WatermarkBase, WatermarkEmbedderBase)
    assert (
        registry["swarmauri.watermarks.VisibleWatermark"]
        == "swarmauri_watermark_visible.VisibleWatermark"
    )
    assert "swarmauri.watermarks.TrustMarkWatermark" not in registry
