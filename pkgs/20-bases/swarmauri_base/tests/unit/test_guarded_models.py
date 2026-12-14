import inspect

import pytest

from swarmauri_base.guarded_models import GuardedModelBase


@pytest.mark.unit
def test_prediction_contract():
    assert inspect.isabstract(GuardedModelBase)
    assert {
        "predict",
        "apredict",
        "batch",
        "abatch",
        "stream",
        "astream",
    } <= GuardedModelBase.__abstractmethods__
