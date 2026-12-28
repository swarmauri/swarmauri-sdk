import asyncio
from importlib.metadata import distribution
from unittest.mock import Mock

import pytest
from swarmauri_base.crypto.enums import ExportPolicy, KeyType, KeyUse
from swarmauri_standard.records.crypto import CryptoKeyRef as KeyRef
from swarmauri_core.signing import ISignature
from swarmauri_core.transports import IHttpClient
from swarmauri_signing_openbao import OpenBaoSigner, __version__

pytestmark = pytest.mark.unit
KEY = KeyRef("publisher", 1, KeyType.EC, (KeyUse.SIGN,), ExportPolicy.NONE)


def make(url="https://bao.test"):
    client = Mock(spec=IHttpClient)
    client.arequest.return_value = Mock()
    client.arequest.return_value.status_code = 200
    return OpenBaoSigner(
        client=client, vault=url, name="publisher", version_number=1
    )


def test_capabilities():
    assert make().supports() == {
        "algs": ("ES256",),
        "signs": ("bytes",),
        "verifies": ("bytes",),
        "features": ("detached_only",),
    }


def test_discovery():
    dist = distribution("swarmauri_signing_openbao")
    assert dist.version == __version__
    (ep,) = dist.entry_points.select(
        group="swarmauri.signings", name="OpenBaoSigner"
    )
    assert ep.load() is OpenBaoSigner


def test_sign_and_verify():
    signer = make()
    assert "client" not in signer.model_dump()
    request = signer.client.arequest
    sig = "vault:v1:MAYCAQECAQE="
    request.return_value.json.return_value = {"data": {"signature": sig}}
    signatures = asyncio.run(signer.sign_bytes(KEY, b"raw", alg="ES256"))
    assert isinstance(signatures[0], ISignature)
    request.assert_awaited_once_with(
        "POST",
        "https://bao.test/v1/transit/sign/publisher/sha2-256",
        follow_redirects=False,
        json={
            "input": "cmF3",
            "key_version": 1,
            "marshaling_algorithm": "asn1",
            "prehashed": False,
        },
    )
    request.return_value.json.return_value = {"data": {"valid": True}}
    assert asyncio.run(signer.verify_bytes(b"raw", signatures))
    assert request.call_args.args[1].endswith("/verify/publisher/sha2-256")
    assert request.call_args.kwargs["json"]["signature"] == sig
    request.return_value.json.return_value = {"data": {"valid": "true"}}
    assert not asyncio.run(signer.verify_bytes(b"raw", signatures))
    request.reset_mock()
    assert not asyncio.run(
        signer.verify_bytes(b"raw", [signatures[0].revised(version=2)])
    )
    request.assert_not_awaited()


@pytest.mark.parametrize(
    "url",
    [
        "http://bao",
        "https://user@bao",
        "https://bao/path",
        "https://bao?x",
        "https://bao#x",
    ],
)
def test_origin(url):
    with pytest.raises(ValueError):
        make(url)


@pytest.mark.parametrize(
    "value", ["vault:v2:MAYCAQECAQE=", "vault:v1:bad!", "vault:v1:YWJj", None]
)
def test_malformed(value):
    signer = make()
    signer.client.arequest.return_value.json.return_value = {
        "data": {"signature": value}
    }
    with pytest.raises(ValueError):
        asyncio.run(signer.sign_bytes(KEY, b"raw", alg="ES256"))


@pytest.mark.parametrize(
    "kwargs",
    [
        dict(kid="other"),
        dict(version=2),
        dict(uses=()),
        dict(material=b"inline"),
        dict(key_type=KeyType.RSA),
        dict(export_policy=ExportPolicy.SECRET_WHEN_ALLOWED),
        dict(export_policy=ExportPolicy.PUBLIC_ONLY),
    ],
)
def test_key_policy(kwargs):
    signer = make()
    with pytest.raises(ValueError):
        asyncio.run(
            signer.sign_bytes(KEY.revised(**kwargs), b"raw", alg="ES256")
        )
    signer.client.arequest.assert_not_awaited()
