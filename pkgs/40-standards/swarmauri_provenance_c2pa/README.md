# swarmauri_provenance_c2pa

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_provenance_c2pa</strong></p>
<p align="center">Embed, inspect and verify C2PA Content Credentials in media with X.509 trust policies.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_provenance_c2pa/"><img alt="pypi: swarmauri_provenance_c2pa" src="https://img.shields.io/pypi/v/swarmauri_provenance_c2pa?labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_c2pa/pyproject.toml"><img alt="Source version: 0.3.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.3.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_c2pa/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_c2pa/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_c2pa/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_c2pa/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_c2pa/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_provenance_c2pa/"><img alt="Monthly PyPI downloads: swarmauri_provenance_c2pa" src="https://img.shields.io/pypi/dm/swarmauri_provenance_c2pa?labelColor=292421&amp;color=08704E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_c2pa/README.md"><img alt="README hits: swarmauri_provenance_c2pa" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_provenance_c2pa/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_c2pa/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_c2pa/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Embed, inspect and verify C2PA Content Credentials in media with X.509 trust policies.

### Why This Package

Keep the returned media bytes. Edit mode records the original as a parent ingredient. For a new image, set source_type to DIGITAL_CREATION or the correct C2PA digital source enum name.

### When to Use

Use C2paProvenance in an application that handles signed content.

### Features

- Embed, inspect and verify C2PA Content Credentials in media with X.509 trust policies.
- Sign through an async SDK signer without exposing the private key.
- Verify manifest and timestamp trust independently, including offline.
- Works with the shared Swarmauri Artifact model.

### Non-Goals

Applications decide which issuers to authorize and which claims to accept.

---

## Getting Started

### Prerequisites

Python 3.11 through 3.15. Use a workspace checkout until the package is released.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
```bash
uv add swarmauri_provenance_c2pa
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
```bash
python -m pip install swarmauri_provenance_c2pa
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
```bash
poetry add swarmauri_provenance_c2pa
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_c2pa/docs/readme/quick_start.py).

```python
from swarmauri_provenance_c2pa import C2paProvenance

print(C2paProvenance().supports().format)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The snippet prints the provider format identifier.

---

## Usage

### Common Workflows

Keep the returned media bytes. Edit mode records the original as a parent ingredient. For a new image, set source_type to DIGITAL_CREATION or the correct C2PA digital source enum name. The example prints `absent`.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_c2pa/docs/readme/usage.py).

```python
from swarmauri_provenance_c2pa import C2paProvenance

import asyncio
from base64 import b64decode
from swarmauri_base.provenance import Artifact
from swarmauri_base.provenance.enums import Status

image = Artifact(
    b64decode(
        "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAA"
        "C0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII="
    ),
    "image/png",
    "pixel.png",
)
provider = C2paProvenance()
result = asyncio.run(provider.verify(image))
assert result.status == Status.ABSENT
print(result.status.value)
```
<!-- readme-standards:end example.usage -->

### Configuration

For local signing, supply a PEM P-256, P-384 or P-521 key in `KeyRef.material` and a leaf-first PEM certificate chain in `certificate_chain`. For remote signing, pass an SDK `ISigning` instance and leave key material unset. Both modes support an approved RFC 3161 `timestamp_url`. The remote and managed trust examples require version 0.2.0 or later.

```python
from swarmauri_core.crypto.types import ExportPolicy, KeyRef, KeyType, KeyUse
from swarmauri_provenance_c2pa import C2paProvenance


async def publish(image, chain, signer):
    key = KeyRef("images", 2, KeyType.EC, (KeyUse.SIGN,), ExportPolicy.NONE)
    provider = C2paProvenance(certificate_chain=chain, signer=signer)
    manifest = await provider.create(image, {"operation": "publication"})
    return (await provider.sign(image, manifest, key)).artifact
```

The leaf certificate selects ES256 (P-256), ES384 (P-384) or ES512 (P-521). The signer implements `sign_bytes(key, payload, alg=...)` and returns one detached DER ECDSA signature over the exact payload using SHA-256, SHA-384 or SHA-512 respectively. The provider verifies it with the leaf key. Signing has a 30-second callback timeout by default and never falls back to local signing on failure. Use the asynchronous tools with loop-bound clients.

See the [OpenBao Transit example](docs/examples/vault_transit.py). Supply a dedicated authenticated `IHttpClient`, an HTTPS OpenBao origin, the matching `algorithm` on `OpenBaoSigner`, a key name and a pinned positive version. Restrict the credential to signing with that key. Configure authentication externally and keep the client open until signing completes.

For private trust, pass PEM roots as `VerificationPolicy.trust_anchors`. For the [official lists](https://github.com/c2pa-org/conformance-public/tree/main/trust-list), install `swarmauri_transport_httpx` or supply another SDK streaming client. Keep signing credentials off this client.

```python
from pathlib import Path
from swarmauri_provenance_c2pa import C2paProvenance, C2paTrustStore
from swarmauri_transport_httpx import HttpxClient


async def verify_public(image):
    async with HttpxClient() as client:
        store = C2paTrustStore(Path(".c2pa-cache"), client=client)
        policy = await store.verification_policy()
    return await C2paProvenance().verify(image, policy=policy)
```

The store checks cached bytes against SHA-256 pins on every read. It refreshes on access after 24 hours. Use `refresh=True` to force a download or `offline=True` to read only the approved cache until expiry. Never derive trust from the image. The bundled December 2026 snapshot expires March 21, 2027 at 14:59:47 UTC. On a list change, independently review both official PEM files and their JSON issue, sequence and next-update fields. Pass replacement `C2paTrustPins(manifest=..., tsa=..., expires=...)` as `pins`, using lowercase SHA-256 digests of the exact PEM bytes and the earlier next-update time in UTC. A changed list requires explicit approval. No background process refreshes a retained policy.

### Error Handling

Handle malformed input at the application boundary. Check verification status before using claims.

### Best Practices

Keep private key material out of logs, metadata and agent prompts.

---

## Package Boundary

### What It Owns

C2paProvenance implements the swarmauri.provenance entry point. Application code owns persistence and authorization.

### Public API and Import Surfaces

Import `C2paProvenance` from `swarmauri_provenance_c2pa`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.provenance` → `C2paProvenance` → `swarmauri_provenance_c2pa:C2paProvenance`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

Provide the signing KeyRef or verification policy per operation.

### Protocol Consumers

Applications using the Swarmauri provenance contract.

### Extensions

Implement IProvenance for another evidence format.

---

## Operations and Readiness

### Operational Requirements

Budget memory for the artifact and any evidence.

### Health and Observability

Record operation outcomes without logging artifact contents.

### Security and Resource Limits

Limit input sizes and use independently configured trust policies.

### Compatibility

Python 3.11 through 3.15 with compatible SDK core and base packages.

---

## Verification

### Tests

Run the package tests with `uv run pytest` in this directory.

### Certification Status

No independent certification is claimed.

### Evidence

See [executable examples](tests/unit/test_readme_sources.py).

---

## FAQ

### Why

The common contract lets applications select an evidence format per workflow.

### How

Run the usage example from the member directory with uv run docs/readme/usage.py.

### When

Verify evidence before relying on issuer claims.

---

## Documentation and Related Packages

### More Documentation

See [usage](docs/readme/usage.py) for the executable example.

### Related Packages

swarmauri_core defines IProvenance and swarmauri_base supplies ProvenanceBase.

### Project Links

<!-- readme-standards:begin project-links -->
- [Documentation](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/40-standards/swarmauri_provenance_c2pa#readme)
- [Homepage](https://github.com/swarmauri/swarmauri-sdk)
- [Source](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/40-standards/swarmauri_provenance_c2pa)
- [pypi: swarmauri_provenance_c2pa](https://pypi.org/project/swarmauri_provenance_c2pa/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Follow the [contribution guide](../../../CONTRIBUTING.md).

### Development Setup

Run `uv sync` from this package directory.

### Notes for Maintainers

Keep example sources and their tests in sync.

---

## Governance

### Ownership and Decision Making

Swarmauri SDK maintainers review changes.

### Standards and Policies

Follow the [README policy](../../../tools/readme/POLICY.md).

### Lifecycle and Migration

Planning release. Retain original evidence when migrating providers.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_c2pa/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_c2pa/NOTICE) for attribution.
<!-- readme-standards:end notices -->
