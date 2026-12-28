from importlib.metadata import distribution
import pytest
from swarmauri_core.certs import ICertService
from swarmauri_certs_c2pa import C2paCertService, __version__


@pytest.mark.unit
def test_entry_point():
    dist = distribution("swarmauri_certs_c2pa")
    assert dist.version == __version__ == "0.1.0"
    (ep,) = dist.entry_points.select(
        group="swarmauri.cert_services", name="C2paCertService"
    )
    assert ep.load() is C2paCertService
    assert issubclass(C2paCertService, ICertService)
