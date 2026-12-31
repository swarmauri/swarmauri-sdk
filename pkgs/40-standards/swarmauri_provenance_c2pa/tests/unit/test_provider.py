import asyncio
import base64
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from runpy import run_path
from unittest.mock import Mock

import c2pa
import httpx
import pytest
from cryptography import x509
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives import serialization as ser
from cryptography.hazmat.primitives.asymmetric import ec
from swarmauri_base.crypto.enums import ExportPolicy, KeyType, KeyUse
from swarmauri_base.crypto import CryptoKeyRef as KeyRef
from swarmauri_base.provenance import Artifact, VerificationPolicy
from swarmauri_base.provenance.enums import Status
from swarmauri_core.signing import ISigning
from swarmauri_base.signing import Signature
from swarmauri_provenance_c2pa import (
    C2paProvenance,
    C2paTrustPins,
    C2paTrustStore,
    C2paVerificationPolicy,
)
from swarmauri_transport_httpx import HttpxClient

exercise = run_path(
    str(Path(__file__).resolve().parents[5] / "tools/provenance/contract.py")
)["exercise"]


def identity(curve=ec.SECP256R1):
    now = datetime.now(timezone.utc)
    root = ec.generate_private_key(ec.SECP256R1())
    key = ec.generate_private_key(curve())

    def name(cn):
        return x509.Name(
            [
                x509.NameAttribute(x509.NameOID.ORGANIZATION_NAME, "SDK Test"),
                x509.NameAttribute(x509.NameOID.COMMON_NAME, cn),
            ]
        )

    def issue(private, ca):
        cert = (
            x509.CertificateBuilder()
            .subject_name(name("Root" if ca else "Signer"))
            .issuer_name(name("Root"))
            .public_key(private.public_key())
            .serial_number(x509.random_serial_number())
            .not_valid_before(now - timedelta(days=1))
            .not_valid_after(now + timedelta(days=1))
            .add_extension(x509.BasicConstraints(ca, None), True)
            .add_extension(
                x509.KeyUsage(
                    True, False, False, False, False, ca, ca, None, None
                ),
                True,
            )
            .add_extension(
                x509.SubjectKeyIdentifier.from_public_key(
                    private.public_key()
                ),
                False,
            )
            .add_extension(
                x509.AuthorityKeyIdentifier.from_issuer_public_key(
                    root.public_key()
                ),
                False,
            )
        )
        if not ca:
            cert = cert.add_extension(
                x509.ExtendedKeyUsage(
                    [x509.ExtendedKeyUsageOID.EMAIL_PROTECTION]
                ),
                False,
            )
        return cert.sign(root, hashes.SHA256()).public_bytes(ser.Encoding.PEM)

    anchor = issue(root, True)
    material = key.private_bytes(
        ser.Encoding.PEM, ser.PrivateFormat.PKCS8, ser.NoEncryption()
    )
    return (
        issue(key, False),
        KeyRef(
            "test",
            1,
            KeyType.EC,
            (KeyUse.SIGN,),
            ExportPolicy.NONE,
            material=material,
        ),
        VerificationPolicy(trust_anchors=anchor.decode()),
    )


def sample_png():
    return base64.b64decode(
        "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII="
    )


@pytest.mark.unit
@pytest.mark.asyncio
@pytest.mark.parametrize("curve", [ec.SECP256R1, ec.SECP384R1, ec.SECP521R1])
async def test_contract(curve):
    cert, key, policy = identity(curve)
    provider = C2paProvenance(
        certificate_chain=cert, source_type="DIGITAL_CREATION"
    )
    png = sample_png()

    def tamper(content):
        i = content.index(b"IDAT") + 5
        return content[:i] + bytes([content[i] ^ 1]) + content[i + 1 :]

    signed = await exercise(
        provider,
        Artifact(png, "image/png", "sample.png"),
        key,
        policy,
        identity()[2],
        tamper,
    )
    with c2pa.Reader("image/png", BytesIO(signed.artifact.content)) as reader:
        assert reader.get_active_manifest()["title"] == "sample.png"
    assert (
        await provider.verify(signed.artifact)
    ).status == Status.VALID_UNTRUSTED
    editor = C2paProvenance(certificate_chain=cert)
    edited = await editor.sign(
        signed.artifact,
        await editor.create(signed.artifact, {"step": "published"}),
        key,
    )
    history = await editor.inspect(edited.artifact)
    assert len(history.data["manifests"]) >= 2

    assert len(await editor.history(edited.artifact)) >= 2
    active = await editor.extract(edited.artifact)
    assert active.data["ingredients"][0]["relationship"] == "parentOf"
    assert (await editor.verify(edited.artifact, policy=policy)).trusted
    with pytest.raises(ValueError, match="edit mode"):
        await provider.sign(
            signed.artifact, await provider.create(signed.artifact, {}), key
        )
    derived = await editor.derive(
        signed.artifact,
        Artifact(png, "image/png", "new.png"),
        await editor.create(
            Artifact(png, "image/png", "new.png"), {"action": "resized"}
        ),
        key,
    )
    assert len(await editor.history(derived.artifact)) >= 2
    assert (await editor.verify(derived.artifact, policy=policy)).trusted


@pytest.mark.unit
@pytest.mark.asyncio
@pytest.mark.parametrize(
    "curve,digest,expected",
    [
        (ec.SECP256R1, hashes.SHA256, "ES256"),
        (ec.SECP384R1, hashes.SHA384, "ES384"),
        (ec.SECP521R1, hashes.SHA512, "ES512"),
    ],
)
async def test_callback_and_trust_domains(curve, digest, expected):
    cert, local, policy = identity(curve)
    private = ser.load_pem_private_key(local.material, None)
    key = KeyRef(
        "kms-id",
        3,
        KeyType.EC,
        (KeyUse.SIGN,),
        ExportPolicy.NONE,
        uri="kms://example/3",
    )
    loop = asyncio.get_running_loop()

    async def sign(ref, payload, *, alg):
        assert asyncio.get_running_loop() is loop
        assert ref is key and ref.material is None and alg == expected
        signature = private.sign(payload, ec.ECDSA(digest()))
        return [
            Signature(ref.kid, ref.version, "DER", "detached", alg, signature)
        ]

    signer = Mock(spec=ISigning)
    signer.sign_bytes.side_effect = sign
    p = C2paProvenance(
        signer=signer, certificate_chain=cert, source_type="DIGITAL_CREATION"
    )
    assert "signer" not in p.model_dump()
    a = Artifact(sample_png(), "image/png", "sample.png")
    manifest = await p.create(a, {"kind": "test"})
    for bad in (local, key.revised(uses=(KeyUse.VERIFY,))):
        with pytest.raises(ValueError):
            await p.sign(a, manifest, bad)
    signer.sign_bytes.assert_not_called()
    signed = (await p.sign(a, manifest, key)).artifact
    signer.sign_bytes.assert_awaited()
    reader = C2paProvenance()
    assert (await reader.verify(signed)).status == Status.VALID_UNTRUSTED
    other = identity()[2].trust_anchors
    expires = datetime.now(timezone.utc) + timedelta(hours=1)
    separate = C2paVerificationPolicy(
        trust_anchors=policy.trust_anchors, tsa_anchors=other, expires=expires
    )
    assert (await reader.verify(signed, policy=separate)).trusted
    swapped = separate.revised(
        trust_anchors=other, tsa_anchors=policy.trust_anchors
    )
    assert (
        await reader.verify(signed, policy=swapped)
    ).status == Status.VALID_UNTRUSTED
    expired = separate.revised(expires=expires - timedelta(hours=2))
    assert (
        await reader.verify(signed, policy=expired)
    ).status == Status.INDETERMINATE

    async def stalled(*args, **kwargs):
        try:
            await asyncio.Event().wait()
        finally:
            cancelled.set()

    cancelled = asyncio.Event()
    signer.sign_bytes.side_effect = stalled
    slow = p.model_copy(update={"signing_timeout": 0.1})
    with pytest.raises(c2pa.C2paError):
        await slow.sign(a, manifest, key)
    await asyncio.wait_for(cancelled.wait(), timeout=2)
    signer.sign_bytes.side_effect = None
    signer.sign_bytes.return_value = [
        Signature(key.kid, 3, "DER", "detached", "ES256", b"invalid")
    ]
    with pytest.raises(c2pa.C2paError):
        await p.sign(a, manifest, key)


@pytest.mark.unit
@pytest.mark.asyncio
async def test_pinned_cache(tmp_path):
    root = identity()[2].trust_anchors.encode()
    tsa = identity()[2].trust_anchors.encode()
    pins = C2paTrustPins(
        manifest=sha256(root).hexdigest(),
        tsa=sha256(tsa).hexdigest(),
        expires=datetime.now(timezone.utc) + timedelta(days=1),
    )
    calls = []

    def serve(request):
        calls.append(request.url)
        assert request.url.host == "raw.githubusercontent.com"
        return httpx.Response(
            200, content=tsa if "TSA-" in request.url.path else root
        )

    async with httpx.AsyncClient(
        transport=httpx.MockTransport(serve)
    ) as session:
        client = HttpxClient(async_client=session)
        store = C2paTrustStore(tmp_path, client=client, pins=pins)
        with pytest.raises(ValueError, match="offline"):
            await store.verification_policy(offline=True, refresh=True)
        with pytest.raises(FileNotFoundError):
            await store.verification_policy(offline=True)
        policy = await store.verification_policy()
        assert policy.trust_anchors == root.decode()
        assert policy.tsa_anchors == tsa.decode()
        assert await store.verification_policy() == policy
        assert len(calls) == 2
        assert await store.verification_policy(refresh=True) == policy
        assert len(calls) == 4
        tsa = root
        with pytest.raises(ValueError, match="SHA-256"):
            await store.verification_policy(refresh=True)
    offline = C2paTrustStore(tmp_path, pins=pins)
    assert await offline.verification_policy(offline=True) == policy
    (tmp_path / (pins.manifest + ".pem")).write_bytes(b"corrupt")
    with pytest.raises(ValueError, match="SHA-256"):
        await offline.verification_policy(offline=True)
    old = replace(pins, expires=pins.expires - timedelta(days=2))
    with pytest.raises(ValueError, match="Expired"):
        await C2paTrustStore(tmp_path, pins=old).verification_policy(
            offline=True
        )


@pytest.mark.example
@pytest.mark.asyncio
async def test_vault_transit_example():
    import json

    example = run_path(
        str(
            Path(__file__).resolve().parents[2]
            / "docs/examples/vault_transit.py"
        )
    )
    cert, local, policy = identity()
    handle = KeyRef("images", 2, KeyType.EC, (KeyUse.SIGN,), ExportPolicy.NONE)
    private = ser.load_pem_private_key(local.material, None)
    version = 2

    def transit(request):
        assert request.method == "POST"
        assert (
            str(request.url)
            == "https://vault.example/v1/transit/sign/images/sha2-256"
        )
        data = json.loads(request.content)
        assert data["key_version"] == 2 and not data["prehashed"]
        assert data["marshaling_algorithm"] == "asn1"
        payload = base64.b64decode(data["input"], validate=True)
        signature = private.sign(payload, ec.ECDSA(hashes.SHA256()))
        value = f"vault:v{version}:" + base64.b64encode(signature).decode()
        return httpx.Response(200, json={"data": {"signature": value}})

    async with httpx.AsyncClient(
        transport=httpx.MockTransport(transit)
    ) as http:
        signer = example["TransitSigner"](
            client=HttpxClient(async_client=http),
            vault="https://vault.example",
            name="images",
            version_number=2,
        )
        image = Artifact(sample_png(), "image/png", "original.png")
        signed = await example["sign_image"](image, handle, cert, signer)
        reader = C2paProvenance()
        assert (await reader.verify(signed.artifact, policy=policy)).trusted
        version = 3
        with pytest.raises(ValueError, match="version"):
            await signer.sign_bytes(handle, b"test", alg="ES256")


@pytest.mark.unit
@pytest.mark.asyncio
@pytest.mark.parametrize(
    "status,body,reason",
    [
        (302, b"", "302"),
        (503, b"", "503"),
        (200, b"x" * (2 * 1024 * 1024 + 1), "too large"),
    ],
)
async def test_download_rejected(tmp_path, status, body, reason):
    def serve(request):
        return httpx.Response(status, content=body)

    pins = C2paTrustPins(
        manifest="1" * 64,
        tsa="2" * 64,
        expires=datetime.now(timezone.utc) + timedelta(days=1),
    )
    async with httpx.AsyncClient(
        transport=httpx.MockTransport(serve)
    ) as session:
        store = C2paTrustStore(
            tmp_path, client=HttpxClient(async_client=session), pins=pins
        )
        with pytest.raises(ValueError, match=reason):
            await store.verification_policy()
    assert not list(tmp_path.iterdir())
