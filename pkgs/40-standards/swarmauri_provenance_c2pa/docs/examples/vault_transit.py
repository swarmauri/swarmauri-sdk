"""Use the SDK OpenBao signer with an authenticated Transit client."""

from swarmauri_values.crypto import CryptoKeyRef as KeyRef
from swarmauri_values.provenance import Artifact, SignedArtifact
from swarmauri_provenance_c2pa import C2paProvenance
from swarmauri_signing_openbao import OpenBaoSigner as TransitSigner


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
