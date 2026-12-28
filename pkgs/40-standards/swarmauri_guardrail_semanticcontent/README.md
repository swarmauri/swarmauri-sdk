# swarmauri_guardrail_semanticcontent

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_guardrail_semanticcontent</strong></p>
<p align="center">Reject content above a semantic risk threshold.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_guardrail_semanticcontent/"><img alt="pypi: swarmauri_guardrail_semanticcontent unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_guardrail_semanticcontent%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_guardrail_semanticcontent/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_guardrail_semanticcontent/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_guardrail_semanticcontent/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_guardrail_semanticcontent/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_guardrail_semanticcontent/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_guardrail_semanticcontent/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_guardrail_semanticcontent/"><img alt="pypi downloads: swarmauri_guardrail_semanticcontent: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_guardrail_semanticcontent%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_guardrail_semanticcontent/README.md"><img alt="README hits: swarmauri_guardrail_semanticcontent" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_guardrail_semanticcontent/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_guardrail_semanticcontent/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_guardrail_semanticcontent/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Reject content above a semantic risk threshold.

### Why This Package

`SemanticContentGuardrail` provides a separately installable implementation for Swarmauri callers.

### When to Use

Use this package when your application needs `SemanticContentGuardrail` without installing the other implementations in this family.

### Features

- Reject content above a semantic risk threshold.
- Use `SemanticContentGuardrail` directly from Python.

### Non-Goals

The public surface is the component and its documented options.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. The source example runs in the SDK workspace.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_guardrail_semanticcontent` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_guardrail_semanticcontent` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_guardrail_semanticcontent` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_guardrail_semanticcontent
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_guardrail_semanticcontent/docs/readme/quick_start.py).

```python
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_semanticcontent import SemanticContentGuardrail


def score(context):
    return 0.1 if context.input == "ok" else 0.9


policy = SemanticContentGuardrail(threshold=0.7, scorer=score)

context = GuardrailContext("run", input="ok")
assert policy.evaluate(context).allowed
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example accepts the first request. The usage example demonstrates a denied request.

---

## Usage

### Common Workflows

Inject a synchronous scorer that receives the full context and returns a number between zero and one. Higher scores indicate greater risk. The example uses a deterministic test double. Applications choose and validate the scoring model. Scorer failures propagate and invalid scores deny admission.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_guardrail_semanticcontent/docs/readme/usage.py).

```python
from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_semanticcontent import SemanticContentGuardrail


def score(context):
    return 0.1 if context.input == "ok" else 0.9


policy = SemanticContentGuardrail(threshold=0.7, scorer=score)

context = GuardrailContext("run", input="other")
assert not policy.evaluate(context).allowed
```
<!-- readme-standards:end example.usage -->

A denied decision includes a reason. The caller enforces the decision.

### Configuration

Configure the component at construction. See [the source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_guardrail_semanticcontent/swarmauri_guardrail_semanticcontent/SemanticContentGuardrail.py) for supported inputs.

### Error Handling

Invalid inputs raise an exception before a result is returned. See the API and package regression tests for concrete cases.

### Best Practices

Use the provided example to exercise the component with your configuration before depending on it.

---

## Package Boundary

### What It Owns

This distribution owns the implementation of SemanticContentGuardrail, its public import and its regression tests.

### Public API and Import Surfaces

Import `SemanticContentGuardrail` from `swarmauri_guardrail_semanticcontent`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.guardrails` → `SemanticContentGuardrail` → `swarmauri_guardrail_semanticcontent:SemanticContentGuardrail`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The package manifest declares the Swarmauri collaborators used by this component.

### Protocol Consumers

Applications can construct the component directly using the import shown above.

### Extensions

Use the corresponding SDK interface when adding another implementation.

---

## Operations and Readiness

### Operational Requirements

Configure the component as shown in the example. Use the same policy for each operation in scope.

### Health and Observability

Use package tests and inspect exceptions from component calls.

### Security and Resource Limits

Supply application-appropriate input sizes and access controls for your use case.

### Compatibility

Version 0.1.0 declares Python 3.11 through 3.15.

---

## Verification

### Tests

Run `uv run --package swarmauri_guardrail_semanticcontent pytest` from the package directory.

### Certification Status

Planning release.

### Evidence

The source examples and package tests document the supported behavior.

---

## FAQ

### Why

Install swarmauri_guardrail_semanticcontent to use this component independently of the standard bundle.

### How

Run the source example under Getting Started.

### When

Rerun the tests when changing the inputs or configuration passed to SemanticContentGuardrail.

---

## Documentation and Related Packages

### More Documentation

See the [component source](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/40-standards/swarmauri_guardrail_semanticcontent).

### Related Packages

See [swarmauri-core](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/10-interfaces/swarmauri_core) for interfaces and shared types.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_guardrail_semanticcontent](https://pypi.org/project/swarmauri_guardrail_semanticcontent/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

See the [contribution guide](https://github.com/swarmauri/swarmauri-sdk/blob/master/CONTRIBUTING.md).

### Development Setup

Use the SDK workspace to run package tests and the README examples.

### Notes for Maintainers

Update both maintained examples when changing the public API.

---

## Governance

### Ownership and Decision Making

The SDK maintainer review process applies.

### Standards and Policies

See the [README policy](https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md).

### Lifecycle and Migration

Install from a checkout while the package is unpublished.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_guardrail_semanticcontent/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_guardrail_semanticcontent/NOTICE) for attribution.
<!-- readme-standards:end notices -->
