from unittest.mock import Mock
from swarmauri_core.transports import IHttpClient
from swarmauri_signing_openbao import OpenBaoSigner

signer = OpenBaoSigner(
    client=Mock(spec=IHttpClient),
    vault="https://bao.example",
    name="publisher",
    version_number=1,
)
print(signer.supports())
