from __future__ import annotations

from swarmauri_base.crypto.errors import IntegrityError, PermissionDenied

import pytest
from cryptography.hazmat.primitives.asymmetric.mlkem import MLKEM768PrivateKey

from swarmauri_base.crypto.enums import ExportPolicy, KeyType, KeyUse
from swarmauri_core.crypto import ICryptoKeyRef
from swarmauri_standard.records.crypto import CryptoKeyRef
from swarmauri_crypto_mlkem import MlKemCrypto
from swarmauri_crypto_composite import CompositeCrypto


@pytest.fixture()
def mlkem_crypto() -> MlKemCrypto:
    return MlKemCrypto()


@pytest.fixture()
def mlkem_keypair() -> tuple[bytes, bytes]:
    kem = MLKEM768PrivateKey.generate()
    return kem.public_key().public_bytes_raw(), kem.private_bytes_raw()


@pytest.fixture()
def mlkem_public_ref(mlkem_keypair: tuple[bytes, bytes]) -> ICryptoKeyRef:
    public, _ = mlkem_keypair
    return CryptoKeyRef(
        kid="mlkem-key",
        version=1,
        key_type=KeyType.MLKEM,
        uses=(KeyUse.WRAP, KeyUse.ENCRYPT, KeyUse.ENCAPS),
        export_policy=ExportPolicy.PUBLIC_ONLY,
        public=public,
    )


@pytest.fixture()
def mlkem_private_ref(mlkem_keypair: tuple[bytes, bytes]) -> ICryptoKeyRef:
    _, private = mlkem_keypair
    return CryptoKeyRef(
        kid="mlkem-key",
        version=1,
        key_type=KeyType.MLKEM,
        uses=(KeyUse.UNWRAP, KeyUse.DECRYPT, KeyUse.DECAPS),
        export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
        material=private,
    )


@pytest.mark.unit
@pytest.mark.asyncio
async def test_encapsulation(
    mlkem_crypto, mlkem_public_ref, mlkem_private_ref
):
    secret, ct = await mlkem_crypto.encaps(mlkem_public_ref)
    assert len(ct) == 1088
    assert await mlkem_crypto.decaps(mlkem_private_ref, ct) == secret
    with pytest.raises(PermissionDenied):
        await mlkem_crypto.encaps(mlkem_private_ref)


@pytest.mark.unit
@pytest.mark.asyncio
@pytest.mark.parametrize("composite", [False, True])
async def test_envelopes(mlkem_public_ref, mlkem_private_ref, composite):
    provider = MlKemCrypto()
    crypto = CompositeCrypto([provider]) if composite else provider
    alg = provider.supports()["wrap"][0]
    dek = b"k" * 32
    wrapped = await crypto.wrap(mlkem_public_ref, dek=dek, wrap_alg=alg)
    assert dek not in wrapped.wrapped
    assert await crypto.unwrap(mlkem_private_ref, wrapped) == dek
    sealed = await crypto.seal(mlkem_public_ref, b"payload", alg=alg)
    assert (
        await crypto.unseal(mlkem_private_ref, sealed, alg=alg) == b"payload"
    )
    with pytest.raises(IntegrityError):
        await provider.unwrap(
            mlkem_private_ref, wrapped.revised(wrapped=sealed)
        )
    with pytest.raises(IntegrityError):
        await provider.unseal(mlkem_private_ref, sealed[:-1])
