from importlib.metadata import distribution
import pytest
from swarmauri_core.certs import ICertService
from swarmauri_certservice_est import EstCertService, __version__


@pytest.mark.unit
def test_entry_point():
    dist = distribution("swarmauri_certservice_est")
    assert dist.version == __version__ == "0.2.0"
    (ep,) = dist.entry_points.select(
        group="swarmauri.cert_services", name="EstCertService"
    )
    assert ep.load() is EstCertService
    assert issubclass(EstCertService, ICertService)
