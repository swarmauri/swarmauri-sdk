import inspect
import pytest
from swarmauri_core.experiments import IExperiment


@pytest.mark.unit
def test_interface():
    assert inspect.isabstract(IExperiment)
    with pytest.raises(TypeError):
        IExperiment()
