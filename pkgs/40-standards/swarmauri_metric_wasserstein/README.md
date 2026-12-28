# swarmauri_metric_wasserstein

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_metric_wasserstein</strong></p>
<p align="center">First Wasserstein distance between finite empirical distributions on the real line.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_metric_wasserstein/"><img alt="pypi: swarmauri_metric_wasserstein unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_metric_wasserstein%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_metric_wasserstein/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_metric_wasserstein/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_metric_wasserstein/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_metric_wasserstein/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_metric_wasserstein/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_metric_wasserstein/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_metric_wasserstein/"><img alt="pypi downloads: swarmauri_metric_wasserstein: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_metric_wasserstein%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_metric_wasserstein/README.md"><img alt="README hits: swarmauri_metric_wasserstein" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_metric_wasserstein/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_metric_wasserstein/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_metric_wasserstein/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

First Wasserstein distance between finite empirical distributions on the real line.

### Why This Package

`WassersteinMetric` provides a separately installable implementation for Swarmauri callers.

### When to Use

Represent each distribution with EmpiricalMeasure. Reordering samples or repeating every observation equally preserves the measure.

### Features

- First Wasserstein distance between finite empirical distributions on the real line.
- Use `WassersteinMetric` directly from Python.

### Non-Goals

The public surface is the component and its documented options.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. The source example runs in the SDK workspace.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_metric_wasserstein` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_metric_wasserstein` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_metric_wasserstein` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_metric_wasserstein
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_metric_wasserstein/docs/readme/quick_start.py).

```python
from swarmauri_metric_wasserstein import EmpiricalMeasure, WassersteinMetric

distance = WassersteinMetric().distance(
    EmpiricalMeasure([0, 2]), EmpiricalMeasure([1, 3])
)
assert distance == 1.0
print(distance)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints 1.0 for a shift by one unit.

---

## Usage

### Common Workflows

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_metric_wasserstein/docs/readme/usage.py).

```python
from swarmauri_metric_wasserstein import EmpiricalMeasure, WassersteinMetric

distance = WassersteinMetric().distance(
    EmpiricalMeasure([1, 2]), EmpiricalMeasure([2, 1, 2, 1])
)
assert distance == 0.0
print(distance)
```
<!-- readme-standards:end example.usage -->

Pass the store to `AgentRunner` to persist a conversation. Use `runner.load(run_id)`
to read the typed run state.

### Configuration

Configure the component at construction. See [the source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_metric_wasserstein/swarmauri_metric_wasserstein/WassersteinMetric.py) for supported inputs.

### Error Handling

Invalid inputs raise an exception before a result is returned. See the API and package regression tests for concrete cases.

### Best Practices

Use the provided example to exercise the component with your configuration before depending on it.

---

## Package Boundary

### What It Owns

The Lean checks cover the finite-grid CDF model. Python tests check the implementation separately.

### Public API and Import Surfaces

Import `WassersteinMetric` from `swarmauri_metric_wasserstein`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.metrics` → `WassersteinMetric` → `swarmauri_metric_wasserstein:WassersteinMetric`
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

Configure the component as shown in the example. Match the lifetime of stored records and injected collaborators to the application.

### Health and Observability

Use package tests and inspect exceptions from component calls.

### Security and Resource Limits

Supply application-appropriate input sizes and access controls for your use case.

### Compatibility

Version 0.1.0 declares Python 3.11 through 3.15.

---

## Verification

### Tests

Run `uv run --package swarmauri_metric_wasserstein pytest` from the package directory.

### Certification Status

Planning release.

### Evidence

The distribution ships the Lean source in its import package under proofs/Laws.lean.

The source examples and package tests document the supported behavior.

---

## FAQ

### Why

Normalizing counts makes equal empirical distributions compare equal, even when their sample sizes differ.

### How

Run the source example under Getting Started.

### When

Re-run the package tests after changing the backend, distance model, or embedding configuration used by your application.

---

## Documentation and Related Packages

### More Documentation

See the [component source](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/40-standards/swarmauri_metric_wasserstein).

### Related Packages

See [swarmauri-core](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/10-interfaces/swarmauri_core) for interfaces and shared types.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_metric_wasserstein](https://pypi.org/project/swarmauri_metric_wasserstein/)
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

Planning version 0.1.0. Install from a checkout while the package is unpublished.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_metric_wasserstein/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_metric_wasserstein/NOTICE) for attribution.
<!-- readme-standards:end notices -->
