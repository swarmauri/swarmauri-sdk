import sys
import types

import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import ed25519

from swarmauri_base.crypto.enums import ExportPolicy, KeyType, KeyUse
from swarmauri_core.crypto import ICryptoKeyRef
from swarmauri_standard.records.crypto import CryptoKeyRef

# Minimal placeholder to ensure plugin import
providers_mod = types.ModuleType("swarmauri_providers")
certs_mod = types.ModuleType("swarmauri_providers.certs")

sys.modules.setdefault("swarmauri_providers", providers_mod)
sys.modules.setdefault("swarmauri_providers.certs", certs_mod)


@pytest.fixture
def make_key_ref():
    def _make() -> ICryptoKeyRef:
        sk = ed25519.Ed25519PrivateKey.generate()
        pem = sk.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8,
            serialization.NoEncryption(),
        )
        return CryptoKeyRef(
            kid="k1",
            version=1,
            key_type=KeyType.ED25519,
            uses=(KeyUse.SIGN,),
            export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
            material=pem,
            public=None,
            tags={},
        )

    return _make
