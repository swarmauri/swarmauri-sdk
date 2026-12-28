from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
from cryptography.hazmat.primitives.asymmetric.mlkem import MLKEM768PrivateKey
import pytest

from swarmauri_mre_crypto_age import AgeMreCrypto


@pytest.fixture
def age_crypto() -> AgeMreCrypto:
    return AgeMreCrypto()


@pytest.mark.unit
def test_serialization(age_crypto: AgeMreCrypto) -> None:
    data = age_crypto.model_dump_json()
    assert age_crypto.id == AgeMreCrypto.model_validate_json(data).id


def _hybrid_keypair() -> tuple[dict[str, object], dict[str, object]]:
    x_sk = X25519PrivateKey.generate()
    x_pk = x_sk.public_key()
    kem = MLKEM768PrivateKey.generate()
    mlkem_pk, mlkem_sk = (
        kem.public_key().public_bytes_raw(),
        kem.private_bytes_raw(),
    )
    recipient_ref = {
        "kind": "hybrid_x25519_mlkem768",
        "x25519": {"kind": "cryptography_obj", "obj": x_pk},
        "mlkem_pk": mlkem_pk,
    }
    identity_ref = {
        "kind": "hybrid_x25519_mlkem768",
        "x25519": {"kind": "cryptography_obj", "obj": x_sk},
        "mlkem_pk": mlkem_pk,
        "mlkem_sk": mlkem_sk,
    }
    return recipient_ref, identity_ref


@pytest.mark.unit
@pytest.mark.asyncio
async def test_encrypt_open_roundtrip(age_crypto: AgeMreCrypto) -> None:
    sk = X25519PrivateKey.generate()
    pk = sk.public_key()
    ref = {"kind": "cryptography_obj", "obj": pk}
    env = await age_crypto.encrypt_for_many([ref], b"hello")
    pt = await age_crypto.open_for(
        {"kind": "cryptography_obj", "obj": sk}, env
    )
    assert pt == b"hello"


@pytest.mark.unit
def test_supports_lists_hybrid(age_crypto: AgeMreCrypto) -> None:
    assert "X25519MLKEM768-SEAL" in tuple(age_crypto.supports()["recipient"])


@pytest.mark.unit
@pytest.mark.asyncio
async def test_encrypt_open_roundtrip_hybrid(age_crypto: AgeMreCrypto) -> None:
    recipient_ref, identity_ref = _hybrid_keypair()
    env = await age_crypto.encrypt_for_many(
        [recipient_ref],
        b"hybrid",
        recipient_alg="X25519MLKEM768-SEAL",
        aad=b"context",
    )
    pt = await age_crypto.open_for(identity_ref, env, aad=b"context")
    assert pt == b"hybrid"
    updated = await age_crypto.rewrap(
        env,
        add=[recipient_ref],
        remove=[env["recipients"][0]["id"]],
        opts={"open_with": identity_ref, "aad": b"context"},
    )
    assert (
        await age_crypto.open_for(identity_ref, updated, aad=b"context")
        == b"hybrid"
    )
    with pytest.raises(ValueError):
        await age_crypto.rewrap(env, recipient_alg="X25519-SEAL")
    updated["recipients"][0]["header"] = b"short"
    with pytest.raises(ValueError):
        await age_crypto.open_for(identity_ref, updated, aad=b"context")
