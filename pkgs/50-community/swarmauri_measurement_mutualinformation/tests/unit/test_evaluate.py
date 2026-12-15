import pytest
from swarmauri_measurement_mutualinformation import (
    MutualInformationMeasurement,
)


@pytest.mark.unit
def test_evaluation(monkeypatch):
    op = MutualInformationMeasurement()
    import numpy as np
    from importlib import import_module

    module = import_module(type(op).__module__)
    monkeypatch.setattr(
        module, "mutual_info_classif", lambda x, y: np.array([0.25, 0.75])
    )
    assert op.evaluate([[1, 2], [2, 3]], [0, 1]) == 0.5
