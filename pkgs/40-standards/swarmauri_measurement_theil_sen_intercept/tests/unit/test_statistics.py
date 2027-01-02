import pytest
from swarmauri_measurement_theil_sen_intercept import (
    TheilSenInterceptMeasurement,
)


def test_conventions():
    x, y = [0, 1, 2], [0, 10, 2]
    assert TheilSenInterceptMeasurement().evaluate(x, y) == 0
    assert TheilSenInterceptMeasurement(method="separate").evaluate(x, y) == 1
    with pytest.raises(ValueError):
        TheilSenInterceptMeasurement().evaluate(x, y, slope=float("nan"))
