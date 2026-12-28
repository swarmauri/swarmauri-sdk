from importlib.metadata import distribution
import pytest
from swarmauri_core.certs import ICertService
from swarmauri_certservice_digicert import DigiCertCertService, __version__


@pytest.mark.unit
def test_entry_point():
    dist = distribution("swarmauri_certservice_digicert")
    assert dist.version == __version__ == "0.1.0"
    (ep,) = dist.entry_points.select(
        group="swarmauri.cert_services", name="DigiCertCertService"
    )
    assert ep.load() is DigiCertCertService
    assert issubclass(DigiCertCertService, ICertService)
