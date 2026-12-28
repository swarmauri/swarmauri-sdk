from unittest.mock import Mock
from swarmauri_core.transports import IHttpClient
from swarmauri_certservice_est import EstCertService

service = EstCertService(
    client=Mock(spec=IHttpClient), origin="https://ca.example"
)
print(service.supports())
