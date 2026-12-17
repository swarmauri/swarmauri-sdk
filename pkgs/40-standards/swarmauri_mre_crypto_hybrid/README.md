# swarmauri_mre_crypto_hybrid

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_mre_crypto_hybrid</strong></p>
<p align="center">X25519 and ML-KEM-768 multi-recipient encryption</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_mre_crypto_hybrid/"><img alt="pypi: swarmauri_mre_crypto_hybrid unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_mre_crypto_hybrid%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_mre_crypto_hybrid/"><img alt="pypi downloads: swarmauri_mre_crypto_hybrid: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_mre_crypto_hybrid%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/README.md"><img alt="README hits: swarmauri_mre_crypto_hybrid" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_mre_crypto_hybrid/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

`swarmauri_mre_crypto_hybrid`: X25519 and ML-KEM-768 multi-recipient encryption

### Why This Package

`swarmauri_mre_crypto_hybrid` isolates this responsibility: X25519 and ML-KEM-768 multi-recipient encryption. Its [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/swarmauri_mre_crypto_hybrid/provider.py) exposes `HybridMreCrypto`, allowing consumers to select this package without treating adjacent packages as part of its public contract.

### When to Use

Choose `swarmauri_mre_crypto_hybrid` when your integration needs X25519 and ML-KEM-768 multi-recipient encryption. Match the imports below to your application boundary and install its declared dependencies before using the example.

### Features

- The version 1 envelope pins X25519 and ML-KEM-768. Other parameter sets require a different envelope profile.

- X25519 and ML-KEM-768 multi-recipient encryption.
- Discover HybridMreCrypto using SDK entry points.

### Non-Goals

`swarmauri_mre_crypto_hybrid` owns X25519 and ML-KEM-768 multi-recipient encryption. Its imports do not by themselves configure credentials, deploy a service, or certify the behavior of its consumers. Dependencies and neighboring packages retain their own documented responsibilities.

---

## Getting Started

### Prerequisites

Python `>=3.11,<3.16` is required. The [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/pyproject.toml) declares runtime dependencies including `swarmauri-core`, `swarmauri-base`, `swarmauri_mre_crypto_mlkem`. Read the example’s inputs and service requirements before execution.

### Installation

> [!TIP]
> `uv` can be installed with `pip install uv` or by following the instructions at [astral.sh/uv](https://docs.astral.sh/uv/).

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_mre_crypto_hybrid` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_mre_crypto_hybrid` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_mre_crypto_hybrid` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_mre_crypto_hybrid
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/docs/readme/quick_start.py).

```python
from swarmauri_mre_crypto_hybrid import HybridMreCrypto

print(HybridMreCrypto().supports())
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints the provider's declared capabilities.

---

## Usage

### Common Workflows

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/docs/readme/usage.py).

```python
import asyncio
from swarmauri_mre_crypto_hybrid import HybridMreCrypto


async def main():
    provider = HybridMreCrypto()
    key = provider.generate_key("desktop")
    other = provider.generate_key("phone")
    env = await provider.encrypt_for_many(
        [key, other], b"example", aad=b"record-1"
    )
    assert await provider.open_for(key, env, aad=b"record-1") == b"example"
    assert await provider.open_for(other, env) == b"example"


asyncio.run(main())
```
<!-- readme-standards:end example.usage -->

Requires OpenSSL 3.5. This experimental SDK format combines ML-KEM and X25519 secrets with HKDF-SHA256 and wraps a content key using AES-256-GCM. Review before production. Removal rotates the content key and cannot revoke older copies.

### Configuration

Configure `swarmauri_mre_crypto_hybrid` through the APIs in [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/swarmauri_mre_crypto_hybrid/provider.py); its [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/pyproject.toml) describes installation requirements, not an implicit service configuration. No additional package-global configuration contract is inferred from dependencies.

### Error Handling

The inspected `swarmauri_mre_crypto_hybrid` source raises `TypeError`, `ValueError`. Handle these at the calling boundary and consult the implementation for the triggering conditions.

### Best Practices

Use the explicit `swarmauri_mre_crypto_hybrid` imports documented below and keep collaborator configuration with the caller. Run the package’s relevant tests after changing `HybridMreCrypto`; an import or successful installation alone does not establish its runtime guarantees.

---

## Package Boundary

### What It Owns

`swarmauri_mre_crypto_hybrid` is located in `standards` and owns X25519 and ML-KEM-768 multi-recipient encryption. Source-declared APIs include `HybridMreCrypto`. The [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/pyproject.toml) records its direct dependency boundary.

### Public API and Import Surfaces

Import namespace: `swarmauri_mre_crypto_hybrid`.

Source-declared exports or types: `HybridMreCrypto`.

Inspect [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/swarmauri_mre_crypto_hybrid/provider.py) for exact signatures; this inventory does not designate every internal module as stable.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.mre_cryptos` → `HybridMreCrypto` → `swarmauri_mre_crypto_hybrid:HybridMreCrypto`
<!-- readme-standards:end entry-points -->

The provider is registered under the `swarmauri.mre_cryptos` entry point as `HybridMreCrypto`.

### Injected Dependencies

The direct installation dependencies of `swarmauri_mre_crypto_hybrid` are `swarmauri-core`, `swarmauri-base`, `swarmauri_mre_crypto_mlkem`. These declarations do not imply automatic provider selection. Pass collaborators through the explicit constructors or call signatures in [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/swarmauri_mre_crypto_hybrid/provider.py).

### Protocol Consumers

No direct package-manifest dependency on `swarmauri_mre_crypto_hybrid` was found in the audited three-repository inventory. External consumers may still use its documented imports or commands.

### Extensions

For `swarmauri_mre_crypto_hybrid`, use the source-declared public interfaces (`HybridMreCrypto`) when composing or extending behavior. Its entry-point section below is authoritative for registered plugins; no additional extension loader is inferred from the package name.

---

## Operations and Readiness

### Operational Requirements

Operate `swarmauri_mre_crypto_hybrid` according to its actual entry points and collaborators. The dependency and Python requirements in the [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/pyproject.toml) are prerequisites; deployment topology, credentials, and readiness remain the responsibility of the consuming application unless explicitly documented above.

### Health and Observability

This README does not establish a standalone health endpoint for `swarmauri_mre_crypto_hybrid`. Observe the concrete caller’s results, exceptions, and existing test reports. An application that embeds this package must define its own health and telemetry contract.

### Security and Resource Limits

Apply the input, credential, and resource constraints implemented in [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/swarmauri_mre_crypto_hybrid/provider.py). The `swarmauri_mre_crypto_hybrid` README gate is a documentation check, not a security review or a substitute for the implementation’s limits and caller authorization.

### Compatibility

This source version of `swarmauri_mre_crypto_hybrid` declares Python `>=3.11,<3.16`. Consult its dependency constraints before upgrading. Source-version and registry-version badges have separate meanings; this migration makes no additional platform or interoperability certification claim.

---

## Verification

### Tests

Run pytest to exercise [provider tests](tests/unit/test_provider.py).

Run `python -m pytest tests/unit/test_readme_sources.py` from the `swarmauri_mre_crypto_hybrid` package directory for the maintained example source checks (Python compilation and non-Python file presence).


The repository README gate also checks the required heading tree, metadata, managed fragments, and referenced files.

### Certification Status

No external certification is asserted for `swarmauri_mre_crypto_hybrid` by this documentation migration. README conformance, example syntax, runtime tests, and protocol or security certification are distinct evidence scopes.

### Evidence

The [README standards CI](https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml) records mechanical documentation results for its tested commit. The [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/swarmauri_mre_crypto_hybrid/provider.py) and example sources support the package-boundary description; external runtime behavior requires its own test evidence.

---

## FAQ

### Why

**Why select this package?** `swarmauri_mre_crypto_hybrid` provides X25519 and ML-KEM-768 multi-recipient encryption; use its own API boundary rather than assuming neighboring packages are bundled or configured automatically.

### How

**How do I start?** Install or synchronize the environment under Getting Started, follow the maintained example for `swarmauri_mre_crypto_hybrid`, and consult [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/swarmauri_mre_crypto_hybrid/provider.py) for the exact types and signatures involved.

### When

**When should I validate an upgrade?** Recheck `swarmauri_mre_crypto_hybrid` whenever its source version, declared collaborators, configuration, or caller changes. Run relevant behavioral tests in addition to the README gate before promotion.

---

## Documentation and Related Packages

### More Documentation

The [repository contribution guide](https://github.com/swarmauri/swarmauri-sdk/blob/master/CONTRIBUTING.md), [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/swarmauri_mre_crypto_hybrid/provider.py), and [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/pyproject.toml) provide the supporting context for `swarmauri_mre_crypto_hybrid`. The [README policy](https://github.com/groupsum/readme-standards/blob/master/docs/outline.md) defines the common document structure.

### Related Packages

- [swarmauri_base](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/20-bases/swarmauri_base/README.md): Reusable Swarmauri base classes, mixins, and dynamic Pydantic component models for composable intelligence infrastructure.
- [swarmauri_core](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/10-interfaces/swarmauri_core/README.md): Core interface contracts and shared types for Swarmauri composable intelligence infrastructure components.

### Project Links

<!-- readme-standards:begin project-links -->
- [pypi: swarmauri_mre_crypto_hybrid](https://pypi.org/project/swarmauri_mre_crypto_hybrid/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

If you want to contribute to swarmauri-sdk, read up on our
[guidelines for contributing](https://github.com/swarmauri/swarmauri-sdk/blob/master/CONTRIBUTING.md)
that will help you get started.

### Development Setup

Work from the `pkgs/40-standards/swarmauri_mre_crypto_hybrid` checkout. Synchronize its declared development environment with uv, then run the relevant package tests and `python -m pytest tests/unit/test_readme_sources.py`. The repository’s dedicated README job installs `readme-standards==0.1.6` without resolving unrelated runtime packages.

### Notes for Maintainers

Keep the KEM and authenticated envelope algorithm identifiers distinct when changing provider routing.

---

## Governance

### Ownership and Decision Making

Changes to `swarmauri_mre_crypto_hybrid` follow the maintainer review process of [swarmauri/swarmauri-sdk](https://github.com/swarmauri/swarmauri-sdk) and its contribution guide. Author attribution remains in the [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/pyproject.toml); this README does not assign new publishing or administrative authority.

### Standards and Policies

`swarmauri_mre_crypto_hybrid` follows the versioned [package-guide-v1 outline](https://github.com/groupsum/readme-standards/blob/master/docs/outline.md). All fixed headings, hierarchy, order, separators, and package-specific branding are checked by CI; reviewers assess the accuracy and usefulness of authored claims.

### Lifecycle and Migration

The `swarmauri_mre_crypto_hybrid` source version is `0.1.0`.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_mre_crypto_hybrid/NOTICE) for attribution.
<!-- readme-standards:end notices -->
