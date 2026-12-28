from importlib.metadata import distribution
import pytest
from swarmauri_core.certs import ICertService
from swarmauri_certservice_sslcom import SslComCertService, __version__


@pytest.mark.unit
def test_entry_point():
    dist = distribution("swarmauri_certservice_sslcom")
    assert dist.version == __version__ == "0.1.0"
    (ep,) = dist.entry_points.select(
        group="swarmauri.cert_services", name="SslComCertService"
    )
    assert ep.load() is SslComCertService
    assert issubclass(SslComCertService, ICertService)
