import pytest
from swarmauri_signing_mldsa import MlDsaSigner


@pytest.mark.unit
@pytest.mark.asyncio
async def test_provider():
    provider = MlDsaSigner()
    key = provider.generate_key("local")
    signed = await provider.sign_bytes(key, b"example")
    assert await provider.verify_bytes(
        b"example", signed, opts={"pubkeys": [key.public]}
    )
    assert not await provider.verify_bytes(
        b"altered", signed, opts={"pubkeys": [key.public]}
    )
    assert not await provider.verify_bytes(
        b"example",
        signed * 2,
        require={"min_signers": 2},
        opts={"pubkeys": [key, key]},
    )
    assert not await provider.verify_bytes(
        b"example",
        signed,
        opts={"pubkeys": [provider.generate_key("other").public]},
    )


@pytest.mark.unit
@pytest.mark.asyncio
async def test_older_system_openssl_keeps_requested_key_type(monkeypatch):
    from types import SimpleNamespace

    from swarmauri_signing_mldsa.provider import native

    monkeypatch.setattr(
        native,
        "library",
        lambda: SimpleNamespace(OpenSSL_version_num=lambda: 0x30400000),
    )
    signer = MlDsaSigner(algorithm="ML-DSA-44")
    key = signer.generate_key("test")
    wrong = MlDsaSigner(algorithm="ML-DSA-65").generate_key("test")
    records = await signer.sign_bytes(key, b"payload")
    assert await signer.verify_bytes(
        b"payload", records, opts={"pubkeys": [key.public]}
    )
    with pytest.raises(ValueError, match="wrong ML-DSA"):
        await signer.sign_bytes(wrong, b"payload")
    for invalid in (wrong.public, key.public + b"x", b""):
        assert not await signer.verify_bytes(
            b"payload", records, opts={"pubkeys": [invalid]}
        )
