from pathlib import Path

from swarmauri_certs_acme import AcmeCertService
from swarmauri_standard.records.crypto import CryptoKeyRef

account_key = CryptoKeyRef(
    kid="example",
    version=1,
    key_type="opaque",
    uses=("sign",),
    export_policy="public_only",
    material=Path("account-key.pem").read_bytes(),
)
service = AcmeCertService(
    account_key=account_key,
    contact_emails=["admin@example.com"],
)

print(service.supports()["features"])
