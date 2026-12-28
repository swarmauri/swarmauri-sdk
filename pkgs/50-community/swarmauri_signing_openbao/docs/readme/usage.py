import asyncio
from unittest.mock import Mock
from swarmauri_base.crypto.enums import ExportPolicy, KeyType, KeyUse
from swarmauri_standard.records.crypto import CryptoKeyRef as KeyRef
from swarmauri_core.transports import IHttpClient
from swarmauri_signing_openbao import OpenBaoSigner


async def publish(client: IHttpClient, document: bytes):
    provider = OpenBaoSigner(
        client=client,
        vault="https://bao.example",
        name="publisher",
        version_number=1,
    )
    key = KeyRef("publisher", 1, KeyType.EC, (KeyUse.SIGN,), ExportPolicy.NONE)
    return await provider.sign_bytes(key, document, alg="ES256")


# Offline example using a synthetic response for transport testing only.
client = Mock(spec=IHttpClient)
client.arequest.return_value = Mock()
response = client.arequest.return_value
response.status_code = 200
response.json.return_value = {"data": {"signature": "vault:v1:MAYCAQECAQE="}}
print(asyncio.run(publish(client, b"example"))[0].format)
