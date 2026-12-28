import pytest
from swarmauri_core.run_stores import IRunStore, IRunCheckpoint


@pytest.mark.parametrize("contract", [IRunStore, IRunCheckpoint])
def test_run_store_contract_is_abstract(contract):
    with pytest.raises(TypeError):
        contract()
