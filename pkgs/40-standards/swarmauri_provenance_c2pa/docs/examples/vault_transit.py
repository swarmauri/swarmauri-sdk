"""Use a dedicated, authenticated SDK HTTP client for Vault Transit."""

from base64 import b64decode, b64encode

from pydantic import Field, HttpUrl, InstanceOf
from swarmauri_base.signing.SigningBase import SigningBase
from swarmauri_standard.records.crypto import CryptoKeyRef as KeyRef
from swarmauri_base.crypto.enums import KeyType, KeyUse
from swarmauri_standard.records.provenance import Artifact, SignedArtifact
from swarmauri_standard.records.signing import Signature
from swarmauri_core.transports import IHttpClient
from swarmauri_provenance_c2pa import C2paProvenance


class TransitSigner(SigningBase):
    """Bind this client to one approved Vault ecdsa-p256 key version."""

    client: InstanceOf[IHttpClient] = Field(exclude=True, repr=False)
    vault: HttpUrl
    name: str = Field(pattern=r"^[a-zA-Z0-9_-]+$")
    version_number: int = Field(gt=0)

    def supports(self):
        return {"sign_bytes": ("ES256",)}

    async def sign_bytes(
        self, key: KeyRef, payload: bytes, *, alg=None, opts=None
    ):
        if (
            self.vault.scheme != "https"
            or self.vault.username
            or self.vault.password
            or self.vault.query
            or self.vault.fragment
            or self.vault.path != "/"
        ):
            raise ValueError("Configure a dedicated HTTPS Vault origin")
        if (
            key.kid != self.name
            or key.version != self.version_number
            or key.key_type != KeyType.EC
            or KeyUse.SIGN not in key.uses
            or key.material is not None
            or alg != "ES256"
            or opts
        ):
            raise ValueError("Unexpected key or signing parameters")
        response = await self.client.arequest(
            "POST",
            f"{self.vault}v1/transit/sign/{self.name}/sha2-256",
            follow_redirects=False,
            json={
                "input": b64encode(payload).decode("ascii"),
                "key_version": self.version_number,
                "marshaling_algorithm": "asn1",
                "prehashed": False,
            },
        )
        response.raise_for_status()
        prefix = f"vault:v{self.version_number}:"
        value = response.json()["data"]["signature"]
        if not value.startswith(prefix):
            raise ValueError("Unexpected signing key version")
        der = b64decode(value[len(prefix) :], validate=True)
        return [Signature(key.kid, key.version, "DER", "detached", alg, der)]


async def sign_image(
    artifact: Artifact,
    key: KeyRef,
    chain: bytes,
    signer: TransitSigner,
) -> SignedArtifact:
    """Preserve the input as an ingredient and sign an edit manifest."""
    provider = C2paProvenance(certificate_chain=chain, signer=signer)
    manifest = await provider.create(artifact, {"operation": "publication"})
    return await provider.sign(artifact, manifest, key)
