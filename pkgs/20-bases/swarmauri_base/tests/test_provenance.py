import pytest
from swarmauri_base.provenance import ProvenanceBase
from swarmauri_base.ComponentBase import ResourceTypes
from swarmauri_core.provenance import IProvenance


@pytest.mark.unit
def test_provenance_base():
    assert issubclass(ProvenanceBase, IProvenance)
    assert (
        ProvenanceBase.model_fields["resource"].default
        == ResourceTypes.PROVENANCE.value
    )
    with pytest.raises(ValueError):
        ProvenanceBase.decode(b'{"issuer":"one","issuer":"two"}')
