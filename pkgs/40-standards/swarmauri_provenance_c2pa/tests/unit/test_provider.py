from datetime import datetime, timedelta, timezone
from pathlib import Path
from runpy import run_path
import base64
import pytest
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization as ser
from cryptography.hazmat.primitives.asymmetric import ec
from swarmauri_core.crypto.types import KeyRef, KeyType, KeyUse, ExportPolicy
from swarmauri_core.provenance import Artifact, VerificationPolicy, Status
from swarmauri_provenance_c2pa import C2paProvenance
from io import BytesIO
import c2pa

exercise = run_path(
    str(Path(__file__).resolve().parents[5] / "tools/provenance/contract.py")
)["exercise"]


def identity():
    now = datetime.now(timezone.utc)
    root = ec.generate_private_key(ec.SECP256R1())
    key = ec.generate_private_key(ec.SECP256R1())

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


@pytest.mark.unit
@pytest.mark.asyncio
async def test_contract():
    cert, key, policy = identity()
    provider = C2paProvenance(
        certificate_chain=cert, source_type="DIGITAL_CREATION"
    )
    png = base64.b64decode(
        "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII="
    )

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
