# swarmauri_crypto_mlkem

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_crypto_mlkem</strong></p>
<p align="center">ML-KEM-768 key encapsulation and authenticated encryption for Swarmauri</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_crypto_mlkem/"><img alt="pypi: swarmauri_crypto_mlkem unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_crypto_mlkem%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/pyproject.toml"><img alt="Source version: 0.1.1" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.1&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_crypto_mlkem/"><img alt="pypi downloads: swarmauri_crypto_mlkem: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_crypto_mlkem%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/README.md"><img alt="README hits: swarmauri_crypto_mlkem" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_crypto_mlkem/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

`swarmauri_crypto_mlkem`: ML-KEM-768 key encapsulation and authenticated encryption for Swarmauri

### Why This Package

`swarmauri_crypto_mlkem` isolates this responsibility: ML-KEM-768 key encapsulation and authenticated encryption for Swarmauri. Its [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/swarmauri_crypto_mlkem/MlKemCrypto.py) exposes `MlKemCrypto`, allowing consumers to select this package without treating adjacent packages as part of its public contract.

### When to Use

Choose `swarmauri_crypto_mlkem` when your integration needs ML-KEM-768 key encapsulation and authenticated encryption for Swarmauri. Match the imports below to your application boundary and install its declared dependencies before using the example.

### Features

- Exchange a shared secret using ML-KEM-512, ML-KEM-768 or ML-KEM-1024. Untagged keys default to ML-KEM-768.
- Inspect `MlKemCrypto().supports()["encaps"]` for available algorithms. Install `swarmauri_crypto_mlkem[openssl]` with a usable OpenSSL 3.5 library for ML-KEM-512 when the Python backend lacks it.
- Use raw public keys and 64-byte private seeds. Set `KeyRef.tags["alg"]` to the FIPS name and keep it with the seed. The SDK authenticates its own envelopes separately from TLS key establishment.
- Wrap data keys or seal messages with HKDF-SHA256 and AES-256-GCM.

### Non-Goals

`swarmauri_crypto_mlkem` owns ML-KEM-768 key encapsulation and authenticated encryption for Swarmauri. Its imports do not by themselves configure credentials, deploy a service, or certify the behavior of its consumers. Dependencies and neighboring packages retain their own documented responsibilities.

---

## Getting Started

### Prerequisites

Python `>=3.11,<3.16` is required. The [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/pyproject.toml) declares runtime dependencies including `swarmauri-core`, `swarmauri-base`, `cryptography`. Read the example’s inputs and service requirements before execution.

### Installation

> [!TIP]
> `uv` can be installed with `pip install uv` or by following the instructions at [astral.sh/uv](https://docs.astral.sh/uv/).

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_crypto_mlkem` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_crypto_mlkem` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_crypto_mlkem` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_crypto_mlkem
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/docs/readme/quick_start.py).

```python
from swarmauri_crypto_mlkem import MlKemCrypto

print(MlKemCrypto().supports()["encaps"])
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The provider lists ML-KEM-768 for encapsulation.

---

## Usage

Import `Exchange` and `respond` from `swarmauri_crypto_mlkem.exchange`.
Create a fresh `client = Exchange(algorithm)` per handshake. The peer calls
`reply, secret = respond(algorithm, client.offer())`. The client recovers
the same secret with `client.finish(reply)`. Select `ML-KEM-768` for the
standalone KEM, `X25519MLKEM768` for the 64-byte concatenated secret, or
`mlkem768x25519-sha256` for the SSH SHA-256 result. SSH inputs and outputs
are the contents of the exchange strings. The transport must authenticate
the transcript and derive session keys before using the result.

### Common Workflows

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/docs/readme/usage.py).

```python
import asyncio

from cryptography.hazmat.primitives.asymmetric.mlkem import MLKEM768PrivateKey
from swarmauri_base.crypto.enums import ExportPolicy, KeyType, KeyUse
from swarmauri_standard.records.crypto import CryptoKeyRef
from swarmauri_crypto_mlkem import MlKemCrypto


async def main():
    kem = MLKEM768PrivateKey.generate()
    public = CryptoKeyRef(
        "demo",
        1,
        KeyType.MLKEM,
        (KeyUse.ENCAPS,),
        ExportPolicy.PUBLIC_ONLY,
        public=kem.public_key().public_bytes_raw(),
    )
    private = CryptoKeyRef(
        "demo",
        1,
        KeyType.MLKEM,
        (KeyUse.DECAPS,),
        ExportPolicy.SECRET_WHEN_ALLOWED,
        material=kem.private_bytes_raw(),
    )
    crypto = MlKemCrypto()
    secret, ciphertext = await crypto.encaps(public)
    assert await crypto.decaps(private, ciphertext) == secret


asyncio.run(main())
```
<!-- readme-standards:end example.usage -->

Send only the ciphertext to the recipient. Keep the shared secret local. Use wrap with a supplied data key or seal with a message for authenticated encryption. These envelopes use a Swarmauri-specific format.

### Configuration

Configure `swarmauri_crypto_mlkem` through the APIs in [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/swarmauri_crypto_mlkem/MlKemCrypto.py); its [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/pyproject.toml) describes installation requirements, not an implicit service configuration. No additional package-global configuration contract is inferred from dependencies.

### Error Handling

The inspected `swarmauri_crypto_mlkem` source raises `TypeError`, `ValueError`. Handle these at the calling boundary and consult the implementation for the triggering conditions.

### Best Practices

Use the explicit `swarmauri_crypto_mlkem` imports documented below and keep collaborator configuration with the caller. Run the package’s relevant tests after changing `MlKemCrypto`; an import or successful installation alone does not establish its runtime guarantees.

---

## Package Boundary

### What It Owns

`swarmauri_crypto_mlkem` is located in `standards` and owns ML-KEM-768 key encapsulation and authenticated encryption for Swarmauri. Source-declared APIs include `MlKemCrypto`. The [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/pyproject.toml) records its direct dependency boundary.

### Public API and Import Surfaces

Import namespace: `swarmauri_crypto_mlkem`.

Source-declared exports or types: `MlKemCrypto`.

Inspect [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/swarmauri_crypto_mlkem/MlKemCrypto.py) for exact signatures; this inventory does not designate every internal module as stable.

### Entry Points

<!-- readme-standards:begin entry-points -->
This package declares no command-line, GUI, or plugin entry points in its manifest.
<!-- readme-standards:end entry-points -->

The provider is registered under the `swarmauri.cryptos` entry point as `MlKemCrypto`.

### Injected Dependencies

The direct installation dependencies of `swarmauri_crypto_mlkem` are `swarmauri-core`, `swarmauri-base`, `cryptography`. These declarations do not imply automatic provider selection. Pass collaborators through the explicit constructors or call signatures in [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/swarmauri_crypto_mlkem/MlKemCrypto.py).

### Protocol Consumers

No direct package-manifest dependency on `swarmauri_crypto_mlkem` was found in the audited three-repository inventory. External consumers may still use its documented imports or commands.

### Extensions

For `swarmauri_crypto_mlkem`, use the source-declared public interfaces (`MlKemCrypto`) when composing or extending behavior. Its entry-point section below is authoritative for registered plugins; no additional extension loader is inferred from the package name.

---

## Operations and Readiness

### Operational Requirements

Operate `swarmauri_crypto_mlkem` according to its actual entry points and collaborators. The dependency and Python requirements in the [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/pyproject.toml) are prerequisites; deployment topology, credentials, and readiness remain the responsibility of the consuming application unless explicitly documented above.

### Health and Observability

This README does not establish a standalone health endpoint for `swarmauri_crypto_mlkem`. Observe the concrete caller’s results, exceptions, and existing test reports. An application that embeds this package must define its own health and telemetry contract.

### Security and Resource Limits

Apply the input, credential, and resource constraints implemented in [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/swarmauri_crypto_mlkem/MlKemCrypto.py). The `swarmauri_crypto_mlkem` README gate is a documentation check, not a security review or a substitute for the implementation’s limits and caller authorization.

### Compatibility

This source version of `swarmauri_crypto_mlkem` declares Python `>=3.11,<3.16`. Consult its dependency constraints before upgrading. Source-version and registry-version badges have separate meanings; this migration makes no additional platform or interoperability certification claim.

---

## Verification

### Tests

Run pytest to exercise [encapsulation and envelope tests](tests/unit/test_MlKemCrypto.py).

Run `python -m pytest tests/unit/test_readme_sources.py` from the `swarmauri_crypto_mlkem` package directory for the maintained example source checks (Python compilation and non-Python file presence).


The repository README gate also checks the required heading tree, metadata, managed fragments, and referenced files.

### Certification Status

No external certification is asserted for `swarmauri_crypto_mlkem` by this documentation migration. README conformance, example syntax, runtime tests, and protocol or security certification are distinct evidence scopes.

### Evidence

The [README standards CI](https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml) records mechanical documentation results for its tested commit. The [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/swarmauri_crypto_mlkem/MlKemCrypto.py) and example sources support the package-boundary description; external runtime behavior requires its own test evidence.

---

## FAQ

### Why

**Why select this package?** `swarmauri_crypto_mlkem` provides ML-KEM-768 key encapsulation and authenticated encryption for Swarmauri; use its own API boundary rather than assuming neighboring packages are bundled or configured automatically.

### How

**How do I start?** Install or synchronize the environment under Getting Started, follow the maintained example for `swarmauri_crypto_mlkem`, and consult [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/swarmauri_crypto_mlkem/MlKemCrypto.py) for the exact types and signatures involved.

### When

**When should I validate an upgrade?** Recheck `swarmauri_crypto_mlkem` whenever its source version, declared collaborators, configuration, or caller changes. Run relevant behavioral tests in addition to the README gate before promotion.

---

## Documentation and Related Packages

### More Documentation

The [repository contribution guide](https://github.com/swarmauri/swarmauri-sdk/blob/master/CONTRIBUTING.md), [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/swarmauri_crypto_mlkem/MlKemCrypto.py), and [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/pyproject.toml) provide the supporting context for `swarmauri_crypto_mlkem`. The [README policy](https://github.com/groupsum/readme-standards/blob/master/docs/outline.md) defines the common document structure.

### Related Packages

- [swarmauri_base](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/20-bases/swarmauri_base/README.md): Reusable Swarmauri base classes, mixins, and dynamic Pydantic component models for composable intelligence infrastructure.
- [swarmauri_core](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/10-interfaces/swarmauri_core/README.md): Core interface contracts and shared types for Swarmauri composable intelligence infrastructure components.

### Project Links

<!-- readme-standards:begin project-links -->
- [pypi: swarmauri_crypto_mlkem](https://pypi.org/project/swarmauri_crypto_mlkem/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

If you want to contribute to swarmauri-sdk, read up on our
[guidelines for contributing](https://github.com/swarmauri/swarmauri-sdk/blob/master/CONTRIBUTING.md)
that will help you get started.

### Development Setup

Work from the `pkgs/40-standards/swarmauri_crypto_mlkem` checkout. Synchronize its declared development environment with uv, then run the relevant package tests and `python -m pytest tests/unit/test_readme_sources.py`. The repository’s dedicated README job installs `readme-standards==0.1.6` without resolving unrelated runtime packages.

### Notes for Maintainers

Keep the KEM and authenticated envelope algorithm identifiers distinct when changing provider routing.

---

## Governance

### Ownership and Decision Making

Changes to `swarmauri_crypto_mlkem` follow the maintainer review process of [swarmauri/swarmauri-sdk](https://github.com/swarmauri/swarmauri-sdk) and its contribution guide. Author attribution remains in the [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/pyproject.toml); this README does not assign new publishing or administrative authority.

### Standards and Policies

`swarmauri_crypto_mlkem` follows the versioned [package-guide-v1 outline](https://github.com/groupsum/readme-standards/blob/master/docs/outline.md). All fixed headings, hierarchy, order, separators, and package-specific branding are checked by CI; reviewers assess the accuracy and usefulness of authored claims.

### Lifecycle and Migration

The `swarmauri_crypto_mlkem` source version is `0.1.0`.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_crypto_mlkem/NOTICE) for attribution.
<!-- readme-standards:end notices -->
