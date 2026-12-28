import pytest
from swarmauri_signing_mldsa import composite


@pytest.mark.unit
def test_ssh_wire():
    public, secret = composite.generate()
    key = composite.public_blob(public)
    blob = composite.sign_blob(secret, b"payload")
    assert composite.verify_blob(key, b"payload", blob)
    assert not composite.verify_blob(key, b"other", blob)
    for pos in (4, 27, -1):
        broken = bytearray(blob)
        broken[pos] ^= 1
        assert not composite.verify_blob(key, b"payload", bytes(broken))
    assert not composite.verify_blob(key, b"payload", blob + b"x")
    assert not composite.verify_blob(key[:-1], b"payload", blob)


@pytest.mark.unit
@pytest.mark.parametrize(
    "alg,size",
    [
        ("ML-DSA-44", 2420),
        ("ML-DSA-65", 3309),
        ("ML-DSA-87", 4627),
        ("ssh-mldsa44-ed25519", 2484),
        ("mldsa44-ed25519", 2484),
    ],
)
@pytest.mark.asyncio
async def test_signatures(alg, size):
    from swarmauri_signing_mldsa import MlDsaSigner

    signer = MlDsaSigner(algorithm=alg)
    key = signer.generate_key("id")
    records = await signer.sign_bytes(key, b"data")
    assert len(records[0].artifact) == size
    assert await signer.verify_bytes(b"data", records, opts={"pubkeys": [key]})
    assert not await signer.verify_bytes(
        b"other", records, opts={"pubkeys": [key]}
    )
