from importlib.metadata import distribution
import pytest
from swarmauri_core.certs import ICertService
from swarmauri_certservice_openbao import OpenBaoCertService, __version__


@pytest.mark.unit
def test_entry_point():
    dist = distribution("swarmauri_certservice_openbao")
    assert dist.version == __version__ == "0.1.0"
    (ep,) = dist.entry_points.select(
        group="swarmauri.cert_services", name="OpenBaoCertService"
    )
    assert ep.load() is OpenBaoCertService
    assert issubclass(OpenBaoCertService, ICertService)
