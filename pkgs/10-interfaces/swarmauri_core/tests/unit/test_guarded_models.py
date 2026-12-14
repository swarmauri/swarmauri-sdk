import inspect

import pytest

from swarmauri_core.guarded_models import IGuardedModel


@pytest.mark.unit
def test_prediction_contract():
    assert inspect.isabstract(IGuardedModel)
    assert {
        "predict",
        "apredict",
        "batch",
        "abatch",
        "stream",
        "astream",
    } <= IGuardedModel.__abstractmethods__
