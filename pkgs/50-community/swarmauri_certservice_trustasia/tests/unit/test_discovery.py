from importlib.metadata import distribution
import pytest
from swarmauri_core.certs import ICertService
from swarmauri_certservice_trustasia import TrustAsiaCertService, __version__


@pytest.mark.unit
def test_entry_point():
    dist = distribution("swarmauri_certservice_trustasia")
    assert dist.version == __version__ == "0.1.0"
    (ep,) = dist.entry_points.select(
        group="swarmauri.cert_services", name="TrustAsiaCertService"
    )
    assert ep.load() is TrustAsiaCertService
    assert issubclass(TrustAsiaCertService, ICertService)
