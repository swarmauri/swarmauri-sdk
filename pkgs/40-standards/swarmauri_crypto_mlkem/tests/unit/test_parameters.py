"""NIST ACVP-Server ML-KEM-keyGen-FIPS203, first case per group."""

import hashlib
import pytest
from swarmauri_crypto_mlkem.parameters import available, key_pair
from swarmauri_crypto_mlkem import MlKemCrypto
from swarmauri_standard.records.crypto import CryptoKeyRef as KeyRef
from swarmauri_base.crypto.enums import KeyType, KeyUse, ExportPolicy
from swarmauri_base.crypto.errors import IntegrityError
from swarmauri_base.key_providers.enums import KeyAlg


@pytest.mark.unit
@pytest.mark.asyncio
@pytest.mark.parametrize(
    "name,seed,digest",
    [
        (
            "ML-KEM-512",
            "65C47C5081A788044013AEBD3F969BB255F31333E028C5EA76AEB049BA086A67F79E9F443EA5C7A8E687AB79CF36AC521F40B777BB09730508BAF649506E8CEC",
            "0111e18260fb793ecf34f8475acc1d27bdb25a2efe48f1ef560f3b219b4de3f1",
        ),
        (
            "ML-KEM-768",
            "662F991D44C84D2580DD89393968EC2DDD33B905195C3596EC5293CD714F78CBC843F5583D31B7593C28859DA3A127764D124352B6A7CC5B87D74FFC22894E05",
            "1d36fae0368a910719b0a7f18524d0c4d4bad9f531a6b83d1b61ad2c37e1b165",
        ),
        (
            "ML-KEM-1024",
            "7C8871D318C2C067887104C7E51C86D10F91CE1EBBFDC1C05584468E878D1114EF0634E59C78932B723A17FD4053A08B61CEAA9ABEF3B2B16E0D4BABEE33A2A0",
            "0dd1df69dfe2385da4c63d10126fac981f52e36658bdc95e1c718c6a34294fc7",
        ),
    ],
)
async def test_fips203(name, seed, digest):
    if name not in tuple(available()):
        pytest.skip("Backend unavailable")
    public, raw = key_pair(KeyAlg(name), bytes.fromhex(seed))
    assert hashlib.sha256(public).hexdigest() == digest
    key = KeyRef(
        "test",
        1,
        KeyType.MLKEM,
        tuple(KeyUse),
        ExportPolicy.SECRET_WHEN_ALLOWED,
        material=raw,
        public=public,
        tags={"alg": name},
    )
    crypto = MlKemCrypto()
    secret, ct = await crypto.encaps(key)
    assert await crypto.decaps(key, ct) == secret
    sealed = await crypto.seal(key, b"message")
    assert await crypto.unseal(key, sealed) == b"message"
    with pytest.raises(IntegrityError):
        await crypto.unseal(key, sealed[:-1])
    assert (
        await crypto.unwrap(key, await crypto.wrap(key, dek=b"secret"))
        == b"secret"
    )


@pytest.mark.unit
@pytest.mark.asyncio
@pytest.mark.parametrize("name", ["ML-KEM-512", "ML-KEM-768", "ML-KEM-1024"])
async def test_cross_provider(name):
    native = pytest.importorskip("swarmauri_crypto_openssl").OpenSslCrypto()
    if name not in native.supports()["encaps"]:
        pytest.skip("Needs OpenSSL 3.5")
    public, raw = key_pair(KeyAlg(name))
    key = KeyRef(
        "test",
        1,
        KeyType.MLKEM,
        tuple(KeyUse),
        ExportPolicy.SECRET_WHEN_ALLOWED,
        material=raw,
        public=public,
        tags={"alg": name},
    )
    for sender, receiver in [(native, MlKemCrypto()), (MlKemCrypto(), native)]:
        secret, ct = await sender.encaps(key)
        assert await receiver.decaps(key, ct) == secret
