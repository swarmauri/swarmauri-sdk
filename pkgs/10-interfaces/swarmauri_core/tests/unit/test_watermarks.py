import inspect
import pytest
from swarmauri_core.watermarks import (
    IWatermarkEmbedder,
    IWatermarkExtractor,
    IWatermarkDetector,
)


@pytest.mark.unit
@pytest.mark.parametrize(
    "profile,method",
    [
        (IWatermarkEmbedder, "embed"),
        (IWatermarkExtractor, "extract"),
        (IWatermarkDetector, "detect"),
    ],
)
def test_watermark_interfaces(profile, method):
    assert inspect.isabstract(profile)
    assert profile.__abstractmethods__ == {method}
