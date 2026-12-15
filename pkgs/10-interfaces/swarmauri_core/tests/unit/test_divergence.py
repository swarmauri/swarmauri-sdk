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
