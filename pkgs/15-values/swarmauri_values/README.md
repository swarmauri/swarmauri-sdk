# swarmauri_values

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_values</strong></p>
<p align="center">Portable Swarmauri records for authorization, billing, execution, model inputs, tools, messages, vectors and provenance.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_values/"><img alt="pypi: swarmauri_values unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_values%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/15-values/swarmauri_values/pyproject.toml"><img alt="Source version: 0.1.1" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.1&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/15-values/swarmauri_values/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/15-values/swarmauri_values/pyproject.toml"><img alt="Layer: values" src="https://img.shields.io/static/v1?label=Layer&amp;message=values&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/15-values/swarmauri_values/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/15-values/swarmauri_values/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/15-values/swarmauri_values/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_values/"><img alt="pypi downloads: swarmauri_values: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_values%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/15-values/swarmauri_values/README.md"><img alt="README hits: swarmauri_values" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/15-values/swarmauri_values/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/15-values/swarmauri_values/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/15-values/swarmauri_values/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Use portable, validated inputs and results across key providers, signers, provenance providers and guardrails.

### Why This Package

Applications can construct and inspect data without loading a component registry or installing a provider.

### When to Use

Choose these types for an artifact, key handle, signature or policy decision shared by multiple implementations.

### Features

- Frozen Pydantic models with positional and named construction
- Domain enums and validated copies through revised()
- Separate public projections for cryptographic key references

### Non-Goals

Applications select a signing provider and enforce trust policy separately.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. The examples run offline with synthetic data.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_values` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_values` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_values` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_values
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/15-values/swarmauri_values/docs/readme/quick_start.py).

```python
from swarmauri_values.provenance import Artifact

original = Artifact(b"before", "image/png", "sample.png")
updated = original.revised(content=b"after")
assert original.content == b"before"
assert updated.content == b"after"
print(updated.name)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example demonstrates the documented `swarmauri_values` source boundary or workflow. Complete its required configuration first. README CI checks the maintained source’s syntax and declarations; it does not claim that external services or the application workflow were exercised.

---

## Usage

### Common Workflows

Inspect a verification decision independently of the signing service.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/15-values/swarmauri_values/docs/readme/usage.py).

```python
from swarmauri_values.provenance import Status, VerificationResult

result = VerificationResult(Status.INVALID, ("Modified content",))
assert not result.trusted
print(result.status.value)
```
<!-- readme-standards:end example.usage -->

### Configuration

Construct values explicitly. No service address, credential or environment variable is required.

### Error Handling

Handle invalid field values as Pydantic validation failures. Duplicate positional and named inputs raise TypeError.

### Best Practices

Use public_payload() for key identity. Treat the full payload and model dumps as sensitive.

---

## Package Boundary

### What It Owns

Domain modules own shared data and validation, including billing, delegation, documents, messages, live models, tools, vectors and provenance.

### Public API and Import Surfaces

Import Artifact from swarmauri_values.provenance or CryptoKeyRef from swarmauri_values.crypto. Import other values from their domain modules.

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

Full key payloads may include software secrets. A frozen model can still contain mutable nested objects.

### Compatibility

During migration the old layer 20 imports resolve to the same classes. Use the domain import paths above in new code. Artifact content and signed evidence remain bytes in Python. Their JSON representation uses a tagged base64 object so binary data survives round trips.

---

## Verification

### Tests

Run pytest tests/unit in the isolated package environment. The suite checks import boundaries, validation and both examples.

### Certification Status

This package is not certified. Constructing a result does not establish the trust of signed media.

### Evidence

See tests/unit/test_values.py and tests/unit/test_readme_sources.py for executable checks.

---

## FAQ

### Why

Shared data must remain usable independently of optional providers.

### How

Import the specific type and construct it with explicit fields. Use revised() to validate a changed copy.

### When

Use a provider for signing or verification. Use this package to carry inputs and results.

---

## Documentation and Related Packages

### More Documentation

See the repository migration guide in docs/migrations/values.md.

### Related Packages

swarmauri_core defines contracts. swarmauri_base provides shared behavior to component implementations.

### Project Links

<!-- readme-standards:begin project-links -->
- [pypi: swarmauri_values](https://pypi.org/project/swarmauri_values/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Add a positive example and a failure case for each changed domain invariant.

### Development Setup

Run uv run --package swarmauri_values pytest from the workspace.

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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/15-values/swarmauri_values/LICENSE).
<!-- readme-standards:end license -->

Apache-2.0

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/15-values/swarmauri_values/NOTICE) for attribution.
<!-- readme-standards:end notices -->
