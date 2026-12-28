# swarmauri_provenance_slsa

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_provenance_slsa</strong></p>
<p align="center">Sign and verify SLSA v1 build provenance in in-toto DSSE envelopes.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_provenance_slsa/"><img alt="pypi: swarmauri_provenance_slsa unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_provenance_slsa%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_slsa/pyproject.toml"><img alt="Source version: 0.2.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_slsa/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_slsa/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_slsa/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_slsa/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_slsa/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_provenance_slsa/"><img alt="pypi downloads: swarmauri_provenance_slsa: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_provenance_slsa%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_slsa/README.md"><img alt="README hits: swarmauri_provenance_slsa" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_provenance_slsa/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_slsa/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_slsa/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Sign and verify SLSA v1 build provenance in in-toto DSSE envelopes.

### Why This Package

Save the DSSE envelope with the build output. The provider records the supplied claims as externalParameters and checks the builder ID, build type and subject digest.

### When to Use

Use SlsaProvenance in an application that handles signed content.

### Features

- Sign and verify SLSA v1 build provenance in in-toto DSSE envelopes.
- Works with the shared Swarmauri Artifact model.

### Non-Goals

A signed predicate does not establish a SLSA build level. The caller must capture all external inputs and authorize the builder.

---

## Getting Started

### Prerequisites

Python 3.11 through 3.15. Use a workspace checkout until the package is released.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_provenance_slsa` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_provenance_slsa` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_provenance_slsa` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_provenance_slsa
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_slsa/docs/readme/quick_start.py).

```python
from swarmauri_provenance_slsa import SlsaProvenance

print(
    SlsaProvenance(
        build_type="https://build.example/v1",
        builder_id="https://ci.example/worker",
    )
    .supports()
    .format
)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The snippet prints the provider format identifier.

---

## Usage

### Common Workflows

Save the DSSE envelope with the build output. The provider records the supplied claims as externalParameters and checks the builder ID, build type and subject digest. The example prints `trusted`.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_slsa/docs/readme/usage.py).

```python
from swarmauri_provenance_slsa import SlsaProvenance

import asyncio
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
provider = SlsaProvenance(
    build_type="https://build.example/v1",
    builder_id="https://ci.example/worker",
)
claims = {"source": "https://example.org/src", "ref": "refs/tags/v1"}
policy = VerificationPolicy(
    trusted_keys=(private.public_key().public_bytes_raw(),)
)

manifest = asyncio.run(provider.create(artifact, claims))
signed = asyncio.run(provider.sign(artifact, manifest, key))

result = asyncio.run(
    provider.verify(artifact, evidence=signed.evidence, policy=policy)
)
assert result.trusted
print(result.status.value)
```
<!-- readme-standards:end example.usage -->

### Configuration

Set builder_id and build_type to the expected URIs. Pass expected_parameters to require an exact match of all external inputs. Leaving it unset checks structure only. Scope trusted Ed25519 keys to that builder.

### Error Handling

Handle malformed input at the application boundary. Check verification status before using claims.

### Best Practices

Keep private key material out of logs, metadata and agent prompts.

---

## Package Boundary

### What It Owns

SlsaProvenance implements the swarmauri.provenance entry point. Application code owns persistence and authorization.

### Public API and Import Surfaces

Import `SlsaProvenance` from `swarmauri_provenance_slsa`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.provenance` → `SlsaProvenance` → `swarmauri_provenance_slsa:SlsaProvenance`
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

Read the [specification](https://slsa.dev/spec/v1.2/build-provenance). See [usage](docs/readme/usage.py) for the executable example.

### Related Packages

swarmauri_core defines IProvenance and swarmauri_base supplies ProvenanceBase.

### Project Links

<!-- readme-standards:begin project-links -->
- [Documentation](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/40-standards/swarmauri_provenance_slsa#readme)
- [Homepage](https://github.com/swarmauri/swarmauri-sdk)
- [Source](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/40-standards/swarmauri_provenance_slsa)
- [pypi: swarmauri_provenance_slsa](https://pypi.org/project/swarmauri_provenance_slsa/)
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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_slsa/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_provenance_slsa/NOTICE) for attribution.
<!-- readme-standards:end notices -->
