import pytest
from swarmauri_measurement_theil_sen_slope import TheilSenSlopeMeasurement


def test_irregular():
    assert (
        TheilSenSlopeMeasurement().evaluate(
            [2, 4, 7, 9, 11], [4, 0, 999, -10, -14]
        )
        == -2
    )


@pytest.mark.parametrize("times", [[0, 0], [1, 0], [1, float("inf")], [1]])
def test_invalid(times):
    with pytest.raises(ValueError):
        TheilSenSlopeMeasurement().evaluate(times, [1, 2])
