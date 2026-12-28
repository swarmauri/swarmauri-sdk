import pytest

from swarmauri_keyprovider_local import LocalKeyProvider
from swarmauri_base.key_providers import KeySpec
from swarmauri_base.key_providers.enums import KeyAlg, KeyClass
from swarmauri_base.crypto.enums import ExportPolicy, KeyUse


@pytest.mark.unit
@pytest.mark.asyncio
async def test_create_ed25519_jwk() -> None:
    kp = LocalKeyProvider()
    spec = KeySpec(
        klass=KeyClass.asymmetric,
        alg=KeyAlg.ED25519,
        uses=(KeyUse.SIGN, KeyUse.VERIFY),
        export_policy=ExportPolicy.PUBLIC_ONLY,
        encoding="PEM",
        private_format="PKCS8",
        public_format="SubjectPublicKeyInfo",
        encryption="NoEncryption",
    )
    ref = await kp.create_key(spec)
    jwk = await kp.get_public_jwk(ref.kid)
    assert jwk["kty"] == "OKP" and jwk["crv"] == "Ed25519"


@pytest.mark.unit
@pytest.mark.asyncio
async def test_create_with_encoding_formats() -> None:
    kp = LocalKeyProvider()
    spec = KeySpec(
        klass=KeyClass.asymmetric,
        alg=KeyAlg.ED25519,
        uses=(KeyUse.SIGN, KeyUse.VERIFY),
        export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
        encoding="PEM",
        private_format="PKCS8",
        public_format="SubjectPublicKeyInfo",
        encryption="NoEncryption",
    )
    ref = await kp.create_key(spec)
    assert ref.public.startswith(b"-----BEGIN PUBLIC KEY-----")
    assert ref.material and ref.material.startswith(
        b"-----BEGIN PRIVATE KEY-----"
    )


@pytest.mark.unit
@pytest.mark.asyncio
async def test_hybrid_rotation():
    provider = LocalKeyProvider()
    spec = KeySpec(
        klass=KeyClass.asymmetric,
        alg=KeyAlg.X25519MLKEM768,
        uses=(KeyUse.ENCRYPT, KeyUse.DECRYPT),
        export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
    )
    ref = await provider.create_key(spec)
    assert (await provider.get_key(ref.kid)).material is None
    imported = await provider.import_key(spec, ref.material)
    assert imported.public == ref.public
    rotated = await provider.rotate_key(imported.kid)
    assert rotated.version == 2 and rotated.public != ref.public
    with pytest.raises(ValueError):
        await provider.import_key(spec, ref.material, public=rotated.public)


@pytest.mark.unit
@pytest.mark.asyncio
async def test_hybrid_provider_interoperability():
    import base64
    import json
    from cryptography.hazmat.primitives.asymmetric.x25519 import (
        X25519PrivateKey,
    )
    from swarmauri_base.crypto.enums import JWAAlg
    from swarmauri_crypto_jwe import JweCrypto
    from swarmauri_mre_crypto_age import AgeMreCrypto

    provider = LocalKeyProvider()
    spec = KeySpec(
        klass=KeyClass.asymmetric,
        alg=KeyAlg.X25519MLKEM768,
        uses=(KeyUse.ENCRYPT, KeyUse.DECRYPT),
        export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
    )
    ref = await provider.create_key(spec)
    public = await provider.get_public_jwk(ref.kid)
    private = json.loads(ref.material)
    assert "secret" not in json.dumps(public)

    def decode(value):
        return base64.urlsafe_b64decode(value + "==")

    x = X25519PrivateKey.from_private_bytes(
        decode(private["x25519"]["secret"])
    )
    jwe = JweCrypto()
    token = await jwe.encrypt_compact(
        payload=b"hello",
        alg=JWAAlg.ECDH_ES_X25519_MLKEM768,
        enc=JWAAlg.A256GCM,
        key=public,
    )
    result = await jwe.decrypt_compact(
        token, ecdh_private_key=x, mlkem_private_key=private["mlkem768"]
    )
    assert result.plaintext == b"hello"

    age = AgeMreCrypto()
    recipient = {
        "kind": "hybrid_x25519_mlkem768",
        "x25519": {
            "kind": "raw_x25519_pk",
            "bytes": decode(public["x25519"]["x"]),
        },
        "mlkem_pk": decode(public["mlkem768"]["pub"]),
    }
    identity = {
        **recipient,
        "x25519": {"kind": "cryptography_obj", "obj": x},
        "mlkem_sk": decode(private["mlkem768"]["secret"]),
    }
    env = await age.encrypt_for_many(
        [recipient], b"hello", recipient_alg="X25519MLKEM768-SEAL"
    )
    assert await age.open_for(identity, env) == b"hello"
