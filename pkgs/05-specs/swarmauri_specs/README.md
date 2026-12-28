# swarmauri_specs

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_specs</strong></p>
<p align="center">Dependency-free wire shapes for SDK certificates, cipher suites, ASGI messages and queued lip-sync events.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_specs/"><img alt="pypi: swarmauri_specs unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_specs%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/05-specs/swarmauri_specs/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/05-specs/swarmauri_specs/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/05-specs/swarmauri_specs/pyproject.toml"><img alt="Layer: specs" src="https://img.shields.io/static/v1?label=Layer&amp;message=specs&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/05-specs/swarmauri_specs/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/05-specs/swarmauri_specs/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/05-specs/swarmauri_specs/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_specs/"><img alt="pypi downloads: swarmauri_specs: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_specs%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/05-specs/swarmauri_specs/README.md"><img alt="README hits: swarmauri_specs" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/05-specs/swarmauri_specs/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/05-specs/swarmauri_specs/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/05-specs/swarmauri_specs/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Share dictionary layouts across SDK interfaces and provider implementations.

### Why This Package

Type checkers and lightweight consumers can use these definitions with only the Python standard library.

### When to Use

Import the relevant domain when preparing a certificate request, inspecting a cipher suite, exchanging ASGI messages or receiving job events.

### Features

- Seven certificate input shapes, including extensions and subject alternative names
- Cipher suite feature, key and operation descriptors
- ASGI messages and queued lip-sync job events

### Non-Goals

Typed dictionaries do not validate untrusted payloads at runtime. Perform validation at the receiving boundary.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. The examples run offline with synthetic data.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_specs` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_specs` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_specs` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_specs
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/05-specs/swarmauri_specs/docs/readme/quick_start.py).

```python
from swarmauri_specs.certs import SubjectSpec

subject: SubjectSpec = {"CN": "example.org"}
print(subject["CN"])
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints the common name from a certificate subject.

---

## Usage

### Common Workflows

Read an ASGI message and inspect its body without starting a server.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/05-specs/swarmauri_specs/docs/readme/usage.py).

```python
from swarmauri_specs.middlewares import ASGIMessage

message: ASGIMessage = {"type": "http.request", "body": b"hello"}
print(message.get("body", b"").decode())
```
<!-- readme-standards:end example.usage -->

### Configuration

No external settings are required.

### Error Handling

Check for optional keys before accessing them. Validate data before accepting it from external sources.

### Best Practices

Use domain-specific names. Keep provider credentials out of example payloads.

---

## Package Boundary

### What It Owns

The certs, cipher_suites, middlewares and video_lipsync modules define thirteen dictionary layouts.

### Public API and Import Surfaces

Use `swarmauri_specs.certs.SubjectSpec`, `swarmauri_specs.cipher_suites.Features`, `swarmauri_specs.middlewares.ASGIMessage` and `swarmauri_specs.video_lipsync.LipSyncJobEvent`.

### Entry Points

<!-- readme-standards:begin entry-points -->
This package declares no command-line, GUI, or plugin entry points in its manifest.
<!-- readme-standards:end entry-points -->

### Injected Dependencies

No provider is required during construction.

### Protocol Consumers

Consumers use the existing swarmauri_core contracts for provider interoperability.

### Extensions

Add shared data to its owning domain. Place implementations and provider-specific configuration with the provider.

---

## Operations and Readiness

### Operational Requirements

Process payloads in memory and bound untrusted input sizes before validation.

### Health and Observability

Check construction and round trips in application tests. Never log raw key material.

### Security and Resource Limits

Do not include private material in key descriptors. Limit untrusted body sizes before decoding.

### Compatibility

The old core imports resolve to the exact same objects. The ASGI shape previously called Message is now exported as ASGIMessage.

---

## Verification

### Tests

Run pytest tests/unit in the isolated package environment. The suite checks typed dictionary keys, isolation and both examples.

### Certification Status

This package is not certified.

### Evidence

See tests/unit/test_specs.py and tests/unit/test_readme_sources.py.

---

## FAQ

### Why

Shared data must remain usable independently of optional providers.

### How

Use the annotations from the relevant module with ordinary Python dictionaries.

### When

Use specs for statically typed dictionaries crossing SDK interface boundaries.

---

## Documentation and Related Packages

### More Documentation

See the repository migration guide in docs/migrations/specs.md.

### Related Packages

swarmauri_core defines contracts. swarmauri_base provides shared behavior to component implementations.

### Project Links

<!-- readme-standards:begin project-links -->
- [pypi: swarmauri_specs](https://pypi.org/project/swarmauri_specs/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Add a positive example and a failure case for each changed domain invariant.

### Development Setup

Run uv run --package swarmauri_specs pytest from the workspace.

### Notes for Maintainers

Check the isolated wheel and keep imports independent of component discovery.

---

## Governance

### Ownership and Decision Making

The SDK maintainers review shared domain types with the families that exchange them.

### Standards and Policies

Follow the repository style guide and package README policy.

### Lifecycle and Migration

This is a planning-stage package. Coordinate changes to wire fields with all affected providers.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/05-specs/swarmauri_specs/LICENSE).
<!-- readme-standards:end license -->

Apache-2.0

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/05-specs/swarmauri_specs/NOTICE) for attribution.
<!-- readme-standards:end notices -->
