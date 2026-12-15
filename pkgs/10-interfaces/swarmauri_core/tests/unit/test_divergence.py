import pytest
from swarmauri_core.axioms import IDivergence, supported_contracts
from swarmauri_core.divergences import IDivergence as PublicDivergence
from swarmauri_core.quasimetrics import IQuasimetric


@pytest.mark.unit
def test_directed_contract():
    assert IDivergence is PublicDivergence
    assert issubclass(IQuasimetric, IDivergence)
    assert supported_contracts(IDivergence.required) == {
        "dissimilarity",
        "divergence",
    }
    with pytest.raises(TypeError):
        IDivergence()


@pytest.mark.unit
def test_measurement_hierarchy():
    from swarmauri_core.metrics.IMetric import IMetric
    from swarmauri_core.axioms import ISemimetric
    from swarmauri_core.pseudometrics.IPseudometric import IPseudometric

    assert issubclass(IMetric, ISemimetric)
    assert issubclass(IMetric, IQuasimetric)
    assert issubclass(IMetric, IPseudometric)
    assert not issubclass(IPseudometric, IDivergence)
    assert IDivergence.__abstractmethods__ == {"evaluate", "evaluate_many"}

    from swarmauri_core.measurements import IPairwiseMeasurement

    for contract in (
        IMetric,
        IPseudometric,
        ISemimetric,
        IQuasimetric,
        IDivergence,
    ):
        assert issubclass(contract, IPairwiseMeasurement)
        assert contract.__abstractmethods__ == {"evaluate", "evaluate_many"}
