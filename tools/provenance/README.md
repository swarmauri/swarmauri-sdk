# Swarmauri content provenance

For the local 0.12 candidate, resolve the facade, seven providers and content tools from the SDK workspace in a fresh Python 3.12 environment. From the repository root run

```powershell
$roots = Import-Csv docs/migrations/sdk-0.12-packages.csv |
    Where-Object { $_.member -match '/swarmauri$|/swarmauri_provenance_|/swarmauri_tool_.*content' } |
    ForEach-Object { '--package'; Split-Path $_.member -Leaf }
uv sync --directory pkgs --python 3.12 --no-dev @roots
.\pkgs\.venv\Scripts\python.exe -I tools/provenance/round_trip.py
```

The wheels cover the SDK changes. Installation also resolves third-party dependencies and existing Swarmauri packages from the configured index.

The [offline example](round_trip.py) discovers seven providers, signs SLSA build evidence through the signing tool and stores it in a simulated Solid pod. It checks that inspection reports unverified claims before the verification tool authenticates them. Expect the final line to read `Build evidence trusted`.

See the [C2PA audit](c2pa-audit.md) for remote signing, trust-list maintenance and production boundaries.

## Choose a provider

| Provider | What to retain | Verification policy |
|---|---|---|
| [JwsProvenance](../../pkgs/40-standards/swarmauri_provenance_jws/README.md) | Original bytes, artifact ID, MIME type and v1 sidecar | Raw Ed25519 public keys |
| [InTotoProvenance](../../pkgs/40-standards/swarmauri_provenance_intoto/README.md) | Original bytes, subject name and DSSE envelope | Raw Ed25519 public keys and a configured predicate URI |
| [C2paProvenance](../../pkgs/40-standards/swarmauri_provenance_c2pa/README.md) | Returned media with embedded credentials | PEM trust anchors |
| [SlsaProvenance](../../pkgs/40-standards/swarmauri_provenance_slsa/README.md) | Build output, subject name and DSSE envelope | Ed25519 keys, builder ID, build type and expected external parameters |
| [W3cProvenance](../../pkgs/40-standards/swarmauri_provenance_w3c/README.md) | Artifact and JWS sidecar with a PROV-O JSON-LD graph | Ed25519 keys, agent, activity and optional source IRI |
| [VcProvenance](../../pkgs/40-standards/swarmauri_provenance_vc/README.md) | Artifact and compact VC JWT | Issuer URI and Ed25519 keys authorized for that issuer |
| [SolidProvenance](../../pkgs/40-standards/swarmauri_provenance_solid/README.md) | Container and resource digest plus the original artifact for detached evidence | The wrapped provider handles verification |

JWS supports the EdDSA profile of the existing image workflow. The original image tool remains available for other signing algorithms. The in-toto provider expects one named subject and one signature. Its default predicate describes application claims. Applications using other predicates must check their semantics.

## Sign and verify a PNG

Provide a P-256 key in unencrypted PKCS#8 PEM, the corresponding C2PA signing certificate chain in PEM and a separately provisioned PEM trust anchor. Protect key access at the application boundary. The [C2PA test](../../pkgs/40-standards/swarmauri_provenance_c2pa/tests/unit/test_provider.py) creates temporary credentials for local verification.

```python
import asyncio
from pathlib import Path
from swarmauri_core.crypto.types import ExportPolicy, KeyRef, KeyType, KeyUse
from swarmauri_core.provenance import Artifact, VerificationPolicy
from swarmauri_provenance_c2pa import C2paProvenance


async def publish():
    source = Artifact(Path("source.png").read_bytes(), "image/png", "source.png")
    provider = C2paProvenance(certificate_chain=Path("chain.pem").read_bytes())
    key = KeyRef(
        "publisher",
        1,
        KeyType.EC,
        (KeyUse.SIGN,),
        ExportPolicy.NONE,
        material=Path("private.pem").read_bytes(),
    )
    manifest = await provider.create(source, {"publisher": "Example Studio"})
    signed = await provider.sign(source, manifest, key)
    policy = VerificationPolicy(trust_anchors=Path("roots.pem").read_text())
    result = await provider.verify(signed.artifact, policy=policy)
    if not result.trusted:
        raise ValueError((result.status, result.findings))
    Path("published.png").write_bytes(signed.artifact.content)


asyncio.run(publish())
```

The default edit workflow records the supplied source as a parent. For changed pixels, call `derive(parent, edited, manifest, key)` with separate artifacts. For newly created media choose an accurate `source_type` such as `DIGITAL_CREATION`. Create mode rejects an existing embedded credential. The reader exposes the active manifest with `extract` and the manifest collection with `history`. Follow ingredient links for lineage. Collection order carries no chronological guarantee.

## Evaluate evidence

`inspect` reads unverified claims. Keep trust anchors and public keys independent of the submitted evidence. For detached evidence, pass `evidence=signed.evidence` to both inspection and verification. A key supplied only in `candidate_keys` can establish signature validity without granting trust. Require `result.trusted` for operations that depend on the configured trust policy, then check claim semantics separately.

Verification reports absent, invalid, valid_untrusted, trusted, unsupported or indeterminate. Remote manifest fetching and live OCSP fetching are disabled in the C2PA configuration. No public trust list is bundled. Use an approved timestamp service if you configure `timestamp_url`.

## Run the tools

The three tools accept application-supplied providers and artifacts. Their synchronous calls take no model arguments. In asynchronous applications use `asign()`, `averify()` or `ainspect()`. The signing tool resolves a key through a callback and gives the signed result to a storage callback. Return only a safe reference from storage. The inspection tool exposes unverified fields, so restrict the data it can access.

Run each member's `docs/readme/usage.py` to exercise its behavior. The shared [contract](contract.py) runs inside each provider's isolated test suite.
