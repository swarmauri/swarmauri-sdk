# swarmauri_provenance_solid

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_provenance_solid</strong></p>
<p align="center">Store and retrieve signed provenance as immutable resources in Solid pods.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_provenance_solid/"><img alt="pypi: swarmauri_provenance_solid unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_provenance_solid%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_solid/pyproject.toml"><img alt="Source version: 0.2.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_solid/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_solid/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_solid/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_solid/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_solid/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_provenance_solid/"><img alt="pypi downloads: swarmauri_provenance_solid: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_provenance_solid%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_solid/README.md"><img alt="README hits: swarmauri_provenance_solid" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_provenance_solid/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_solid/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_solid/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Store and retrieve signed provenance as immutable resources in Solid pods.

### Why This Package

The default JWS provider signs locally. Call publish to create a binary resource under its SHA-256 digest. Use fetch with the saved digest, then verify the returned evidence against the original artifact. The example uses an in-memory HTTP transport.

### When to Use

Use SolidProvenance in an application that handles signed content.

### Features

- Store and retrieve signed provenance as immutable resources in Solid pods.
- Works with the shared Swarmauri Artifact model.

### Non-Goals

The client supplies authentication and access control. Conditional PUT refuses replacement on a compliant server. A matching resource digest alone does not authenticate its issuer.

---

## Getting Started

### Prerequisites

Python 3.11 through 3.15. Use a workspace checkout until the package is released.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_provenance_solid` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_provenance_solid` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_provenance_solid` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_provenance_solid
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_solid/docs/readme/quick_start.py).

```python
from swarmauri_provenance_solid import SolidProvenance

print(SolidProvenance().supports().format)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The snippet prints the provider format identifier.

---

## Usage

### Common Workflows

The default JWS provider signs locally. Call publish to create a binary resource under its SHA-256 digest. Use fetch with the saved digest, then verify the returned evidence against the original artifact. The example uses an in-memory HTTP transport. The example prints `trusted`.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_solid/docs/readme/usage.py).

```python
from swarmauri_provenance_solid import SolidProvenance

import asyncio
import httpx
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from swarmauri_standard.records.crypto import CryptoKeyRef as KeyRef
from swarmauri_base.crypto.enums import KeyType, KeyUse, ExportPolicy
from swarmauri_standard.records.provenance import Artifact, VerificationPolicy

private = Ed25519PrivateKey.generate()
key = KeyRef(
    "demo",
    1,
    KeyType.ED25519,
    (KeyUse.SIGN,),
    ExportPolicy.NONE,
    material=private.private_bytes_raw(),
)
artifact = Artifact(b"example", "text/plain", "example.txt")
provider = SolidProvenance()
claims = {"issuer": "Example"}
policy = VerificationPolicy(
    trusted_keys=(private.public_key().public_bytes_raw(),)
)

manifest = asyncio.run(provider.create(artifact, claims))
signed = asyncio.run(provider.sign(artifact, manifest, key))


# Simulate a Solid server locally. Supply an authenticated client in use.
resources = {}


def handle(request):
    if request.method == "PUT":
        resources[request.url] = request.content
        return httpx.Response(201)
    return httpx.Response(200, content=resources[request.url])


async def round_trip():
    container = "https://pod.example/evidence/"
    async with httpx.AsyncClient(
        transport=httpx.MockTransport(handle)
    ) as client:
        digest = await provider.publish(client, container, signed)
        evidence = await provider.fetch(client, container, digest)
    return await provider.verify(artifact, evidence=evidence, policy=policy)


result = asyncio.run(round_trip())
assert result.trusted
print(result.status.value)
```
<!-- readme-standards:end example.usage -->

### Configuration

Pass an authenticated httpx.AsyncClient and an approved HTTPS container URL ending in a slash. Keep the digest independently. Detached providers upload only the sidecar. Embedded providers upload the entire signed asset. The default fetch limit is 16 MiB.

### Error Handling

Handle malformed input at the application boundary. Check verification status before using claims.

### Best Practices

Keep private key material out of logs, metadata and agent prompts.

---

## Package Boundary

### What It Owns

SolidProvenance implements the swarmauri.provenance entry point. Application code owns persistence and authorization.

### Public API and Import Surfaces

Import `SolidProvenance` from `swarmauri_provenance_solid`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.provenance` → `SolidProvenance` → `swarmauri_provenance_solid:SolidProvenance`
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

Read the [specification](https://solidproject.org/TR/protocol). See [usage](docs/readme/usage.py) for the executable example.

### Related Packages

swarmauri_core defines IProvenance and swarmauri_base supplies ProvenanceBase.

### Project Links

<!-- readme-standards:begin project-links -->
- [Documentation](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/40-standards/swarmauri_provenance_solid#readme)
- [Homepage](https://github.com/swarmauri/swarmauri-sdk)
- [Source](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/40-standards/swarmauri_provenance_solid)
- [pypi: swarmauri_provenance_solid](https://pypi.org/project/swarmauri_provenance_solid/)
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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_solid/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_solid/NOTICE) for attribution.
<!-- readme-standards:end notices -->
