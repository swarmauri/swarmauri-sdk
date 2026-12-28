# swarmauri_transportcapabilities_default

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_transportcapabilities_default</strong></p>
<p align="center">Advertise transport protocols, messaging modes, security and address schemes.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_transportcapabilities_default/"><img alt="pypi: swarmauri_transportcapabilities_default unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_transportcapabilities_default%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_transportcapabilities_default/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_transportcapabilities_default/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_transportcapabilities_default/pyproject.toml"><img alt="Layer: swarmauri_standard" src="https://img.shields.io/static/v1?label=Layer&amp;message=swarmauri_standard&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_transportcapabilities_default/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_transportcapabilities_default/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_transportcapabilities_default/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_transportcapabilities_default/"><img alt="pypi downloads: swarmauri_transportcapabilities_default: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_transportcapabilities_default%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_transportcapabilities_default/README.md"><img alt="README hits: swarmauri_transportcapabilities_default" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/30-standard-kernel/swarmauri_transportcapabilities_default/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_transportcapabilities_default/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_transportcapabilities_default/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Advertise transport protocols, messaging modes, security and address schemes. Use frozensets for advertised capabilities and query them before dispatch.

### Why This Package

Share validated, immutable values between services without adding concrete dependencies to interface definitions.

### When to Use

Choose this package when working with `TransportCapabilities` in an SDK application.

### Features

- Advertise transport protocols, messaging modes, security and address schemes.
- Preserve field order for positional construction.
- Serialize domain fields with `to_payload()` and reconstruct the original values.

### Non-Goals

The host authenticates callers, enforces policy and manages persistence.

---

## Getting Started

### Prerequisites

Python `>=3.11,<3.16` is required. The [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_transportcapabilities_default/pyproject.toml) declares runtime dependencies including `swarmauri-core`, `swarmauri-base`. Read the example’s inputs and service requirements before execution.

### Installation

Use the matching workspace versions of `swarmauri_core` and `swarmauri_base` with Python 3.11 through 3.15. Until publication, use the local workspace commands under Verification.

```sh
uv pip install ./pkgs/30-standard-kernel/swarmauri_transportcapabilities_default
pip install ./pkgs/30-standard-kernel/swarmauri_transportcapabilities_default
```

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_transportcapabilities_default` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_transportcapabilities_default` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_transportcapabilities_default` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_transportcapabilities_default
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_transportcapabilities_default/docs/readme/quick_start.py).

```python
from swarmauri_base.transports.enums import (
    Protocol,
    IOModel,
    Cast,
    Feature,
    SecurityMode,
    AddressScheme,
)
from swarmauri_transportcapabilities_default import TransportCapabilities

item = TransportCapabilities(
    frozenset({Protocol.UDP}),
    IOModel.DATAGRAM,
    frozenset({Cast.UNICAST}),
    frozenset({Feature.RELIABLE}),
    SecurityMode.NONE,
    frozenset({AddressScheme.UDP}),
)
assert type(item)(**item.to_payload()) == item
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example constructs a validated value and exits without output when the assertions pass.

---

## Usage

### Common Workflows

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_transportcapabilities_default/docs/readme/usage.py).

```python
from swarmauri_base.transports.enums import (
    Protocol,
    IOModel,
    Cast,
    Feature,
    SecurityMode,
    AddressScheme,
)
from swarmauri_transportcapabilities_default import TransportCapabilities

item = TransportCapabilities(
    frozenset({Protocol.UDP}),
    IOModel.DATAGRAM,
    frozenset({Cast.UNICAST}),
    frozenset({Feature.RELIABLE}),
    SecurityMode.NONE,
    frozenset({AddressScheme.UDP}),
)
assert Protocol.UDP in item.protocols
assert type(item)(**item.to_payload()) == item
```
<!-- readme-standards:end example.usage -->

Use frozensets for advertised capabilities and query them before dispatch.

### Configuration

Pass the domain fields directly to the constructor. No service configuration is required.

### Error Handling

Handle validation failures at the input boundary. Reject invalid data before saving or dispatching work.

### Best Practices

Use frozensets for advertised capabilities and query them before dispatch.

---

## Package Boundary

### What It Owns

Advertise transport protocols, messaging modes, security and address schemes. The default implementation belongs to the standard kernel.

### Public API and Import Surfaces

Import TransportCapabilities from `swarmauri_transportcapabilities_default`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.transport_capabilities` → `TransportCapabilities` → `swarmauri_transportcapabilities_default:TransportCapabilities`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

These records require no injected services. Install the dependencies declared in pyproject.toml.

### Protocol Consumers

SDK services use these values through the transports interfaces in `swarmauri_core`.

### Extensions

Extend the matching registered base in `swarmauri_base.transports` to provide another implementation.

---

## Operations and Readiness

### Operational Requirements

Python 3.11 through 3.15 and the package dependencies are sufficient for the examples.

### Health and Observability

The package starts no server. Verify construction and payload round trips with the unit tests.

### Security and Resource Limits

Treat payloads as sensitive. Validate external input before using records to make authorization decisions.

### Compatibility

This source version of `swarmauri_transportcapabilities_default` declares Python `>=3.11,<3.16`. Consult its dependency constraints before upgrading. Source-version and registry-version badges have separate meanings; this migration makes no additional platform or interoperability certification claim.

---

## Verification

### Tests

From `pkgs/`, with the workspace dependencies installed:

```sh
uv run --package swarmauri_transportcapabilities_default --directory 30-standard-kernel/swarmauri_transportcapabilities_default pytest
uv run --package swarmauri_transportcapabilities_default --directory 30-standard-kernel/swarmauri_transportcapabilities_default ruff check .
```

Unit tests exercise the record constructors, serialization, entry points and inheritance order without external services.

### Certification Status

No external certification is asserted for `swarmauri_transportcapabilities_default` by this documentation migration. README conformance, example syntax, runtime tests, and protocol or security certification are distinct evidence scopes.

### Evidence

The [README standards CI](https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml) records mechanical documentation results for its tested commit. The [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_transportcapabilities_default/swarmauri_transportcapabilities_default/__init__.py) and example sources support the package-boundary description; external runtime behavior requires its own test evidence.

---

## FAQ

### Why

Advertise transport protocols, messaging modes, security and address schemes.

### How

**How do I start?** Install or synchronize the environment under Getting Started, follow the maintained example for `swarmauri_transportcapabilities_default`, and consult [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_transportcapabilities_default/swarmauri_transportcapabilities_default/__init__.py) for the exact types and signatures involved.

### When

**When should I validate an upgrade?** Recheck `swarmauri_transportcapabilities_default` whenever its source version, declared collaborators, configuration, or caller changes. Run relevant behavioral tests in addition to the README gate before promotion.

---

## Documentation and Related Packages

### More Documentation

The [repository contribution guide](https://github.com/swarmauri/swarmauri-sdk/blob/master/CONTRIBUTING.md), [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_transportcapabilities_default/swarmauri_transportcapabilities_default/__init__.py), and [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_transportcapabilities_default/pyproject.toml) provide the supporting context for `swarmauri_transportcapabilities_default`. The [README policy](https://github.com/groupsum/readme-standards/blob/master/docs/outline.md) defines the common document structure.

### Related Packages

- [swarmauri_base](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/20-bases/swarmauri_base/README.md): Reusable Swarmauri base classes, mixins, and dynamic Pydantic component models for composable intelligence infrastructure.
- [swarmauri_core](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/10-interfaces/swarmauri_core/README.md): Core interface contracts and shared types for Swarmauri composable intelligence infrastructure components.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_transportcapabilities_default](https://pypi.org/project/swarmauri_transportcapabilities_default/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Follow the repository [contribution guide](https://github.com/swarmauri/swarmauri-sdk/blob/master/AGENTS.md).

### Development Setup

Work from the `pkgs/30-standard-kernel/swarmauri_transportcapabilities_default` checkout. Synchronize its declared development environment with uv, then run the relevant package tests and `python -m pytest tests/unit/test_readme_sources.py`. The repository’s dedicated README job installs `readme-standards==0.1.6` without resolving unrelated runtime packages.

### Notes for Maintainers

Edit authored prose directly in this `swarmauri_transportcapabilities_default` README. Update source examples in `docs/readme/`, then run `readme-standards render --root . --write` from the package directory and review the diff. Required headings and generated blocks come from package-guide-v1.

---

## Governance

### Ownership and Decision Making

Changes to `swarmauri_transportcapabilities_default` follow the maintainer review process of [swarmauri/swarmauri-sdk](https://github.com/swarmauri/swarmauri-sdk) and its contribution guide. Author attribution remains in the [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_transportcapabilities_default/pyproject.toml); this README does not assign new publishing or administrative authority.

### Standards and Policies

`swarmauri_transportcapabilities_default` follows the versioned [package-guide-v1 outline](https://github.com/groupsum/readme-standards/blob/master/docs/outline.md). All fixed headings, hierarchy, order, separators, and package-specific branding are checked by CI; reviewers assess the accuracy and usefulness of authored claims.

### Lifecycle and Migration

Version `0.1.0` is the initial workspace implementation. Update imports to use `swarmauri_transportcapabilities_default` for construction and `swarmauri_core.transports` for contracts.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_transportcapabilities_default/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_transportcapabilities_default/NOTICE) for attribution.
<!-- readme-standards:end notices -->
