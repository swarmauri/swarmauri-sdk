from unittest.mock import Mock
from swarmauri_core.transports import IHttpClient
from swarmauri_certservice_openbao import OpenBaoCertService

service = OpenBaoCertService(
    client=Mock(spec=IHttpClient),
    vault="https://bao.example",
    name="media",
    version_number=1,
)
print(service.supports())
