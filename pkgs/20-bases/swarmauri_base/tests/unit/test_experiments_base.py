import pytest
from swarmauri_base.experiments import ExperimentBase
from swarmauri_core.experiments import IExperiment


@pytest.mark.unit
def test_resource():
    assert issubclass(ExperimentBase, IExperiment)
    assert ExperimentBase.model_fields["resource"].default == "Experiment"
