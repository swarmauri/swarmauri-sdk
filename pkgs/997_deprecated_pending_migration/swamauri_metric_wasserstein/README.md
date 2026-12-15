# swamauri_metric_wasserstein

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swamauri_metric_wasserstein</strong></p>
<p align="center">Deprecated vector adapter. Use swarmauri_pseudometric_wasserstein for samples or swarmauri_metric_wasserstein for measures.</p>
<p align="center">
<a href="https://pypi.org/project/swamauri_metric_wasserstein/"><img alt="pypi: swamauri_metric_wasserstein" src="https://img.shields.io/pypi/v/swamauri_metric_wasserstein?labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/pyproject.toml"><img alt="Source version: 0.11.0.dev3" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.11.0.dev3&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/pyproject.toml"><img alt="Layer: deprecated" src="https://img.shields.io/static/v1?label=Layer&amp;message=deprecated&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/README.md#lifecycle-and-migration"><img alt="Lifecycle: deprecated" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=deprecated&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swamauri_metric_wasserstein/"><img alt="Monthly PyPI downloads: swamauri_metric_wasserstein" src="https://img.shields.io/pypi/dm/swamauri_metric_wasserstein?labelColor=292421&amp;color=08704E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/README.md"><img alt="README hits: swamauri_metric_wasserstein" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

This package is deprecated and will be removed from the active Swarmauri workspace by `0.12.0`.
Migrate explicit imports before removing this dependency.

`swamauri_metric_wasserstein` provides a Swarmauri-compatible metric class
for computing the first Wasserstein distance (Earth Mover's Distance) between
numeric vectors.

### Why This Package

The adapter keeps the historical class name and accepts SDK vectors during the migration window.

### When to Use

Use this adapter only while migrating code that imports the misspelled package.

### Features

- Preserves the legacy WassersteinMetric import and vector methods.
- Delegates the CDF calculation to the corrected providers.
- Includes helper methods for batched `distances` and `similarities`.
- Supports Python 3.11 through 3.15.

### Non-Goals

This adapter validates legacy vector inputs and preserves existing error messages.

---

## Getting Started

### Prerequisites

Python `>=3.11,<3.16` is required. The [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/pyproject.toml) declares runtime dependencies including `swarmauri-core`, `swarmauri-base`, `swarmauri-standard`. Read the example’s inputs and service requirements before execution.

### Installation

```bash
uv pip install swamauri_metric_wasserstein
```

#### Install with uv

<!-- readme-standards:begin installation.uv -->
```bash
uv add swamauri_metric_wasserstein
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
```bash
python -m pip install swamauri_metric_wasserstein
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
```bash
poetry add swamauri_metric_wasserstein
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/docs/readme/quick_start.py).

```python
from swamauri_metric_wasserstein import WassersteinMetric
from swarmauri_vector_default import Vector

vector_a = Vector(value=[0.0, 1.0, 2.0])
vector_b = Vector(value=[0.0, 1.0, 2.0])

distance_calculator = WassersteinMetric()

distance = distance_calculator.distance(vector_a, vector_b)
similarity = distance_calculator.similarity(vector_a, vector_b)

print(f"Distance: {distance}")
print(f"Similarity: {similarity}")
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example demonstrates the documented `swamauri_metric_wasserstein` source boundary or workflow. Complete its required configuration first. README CI checks the maintained source’s syntax and declarations; it does not claim that external services or the application workflow were exercised.

---

## Usage

### Common Workflows

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/docs/readme/usage.py).

```python
from swamauri_metric_wasserstein import WassersteinMetric
from swarmauri_vector_default import Vector

vector_a = Vector(value=[0.0, 1.0, 2.0])
vector_b = Vector(value=[0.0, 1.0, 2.0])

distance_calculator = WassersteinMetric()

distance = distance_calculator.distance(vector_a, vector_b)
similarity = distance_calculator.similarity(vector_a, vector_b)

print(f"Distance: {distance}")
print(f"Similarity: {similarity}")
```
<!-- readme-standards:end example.usage -->

### Configuration

Configure `swamauri_metric_wasserstein` through the APIs in [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/swamauri_metric_wasserstein/__init__.py); its [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/pyproject.toml) describes installation requirements, not an implicit service configuration. No additional package-global configuration contract is inferred from dependencies.

### Error Handling

The inspected `swamauri_metric_wasserstein` source raises `ValueError`. Handle these at the calling boundary and consult the implementation for the triggering conditions.

### Best Practices

Use the explicit `swamauri_metric_wasserstein` imports documented below and keep collaborator configuration with the caller. Run the package’s relevant tests after changing `WassersteinMetric`; an import or successful installation alone does not establish its runtime guarantees.

---

## Package Boundary

### What It Owns

Layer 997 preserves the old vector API until consumers migrate to the corrected packages.

### Public API and Import Surfaces

Import namespace: `swamauri_metric_wasserstein`.

Source-declared exports or types: `WassersteinMetric`.

Inspect [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/swamauri_metric_wasserstein/__init__.py) for exact signatures; this inventory does not designate every internal module as stable.

### Entry Points

<!-- readme-standards:begin entry-points -->
This package declares no command-line, GUI, or plugin entry points in its manifest.
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The direct installation dependencies of `swamauri_metric_wasserstein` are `swarmauri-core`, `swarmauri-base`, `swarmauri-standard`. These declarations do not imply automatic provider selection. Pass collaborators through the explicit constructors or call signatures in [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/swamauri_metric_wasserstein/__init__.py).

### Protocol Consumers

No direct package-manifest dependency on `swamauri_metric_wasserstein` was found in the audited three-repository inventory. External consumers may still use its documented imports or commands.

### Extensions

Use explicit imports during migration. Plugin discovery belongs to the corrected packages.

---

## Operations and Readiness

### Operational Requirements

Operate `swamauri_metric_wasserstein` according to its actual entry points and collaborators. The dependency and Python requirements in the [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/pyproject.toml) are prerequisites; deployment topology, credentials, and readiness remain the responsibility of the consuming application unless explicitly documented above.

### Health and Observability

This README does not establish a standalone health endpoint for `swamauri_metric_wasserstein`. Observe the concrete caller’s results, exceptions, and existing test reports. An application that embeds this package must define its own health and telemetry contract.

### Security and Resource Limits

Apply the input, credential, and resource constraints implemented in [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/swamauri_metric_wasserstein/__init__.py). The `swamauri_metric_wasserstein` README gate is a documentation check, not a security review or a substitute for the implementation’s limits and caller authorization.

### Compatibility

This source version of `swamauri_metric_wasserstein` declares Python `>=3.11,<3.16`. Consult its dependency constraints before upgrading. Source-version and registry-version badges have separate meanings; this migration makes no additional platform or interoperability certification claim.

---

## Verification

### Tests

Run `python -m pytest tests/unit/test_readme_sources.py` from the `swamauri_metric_wasserstein` package directory for the maintained example source checks (Python compilation and non-Python file presence). Existing package tests include:

- [tests/test_readme_example.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/tests/test_readme_example.py)

The repository README gate also checks the required heading tree, metadata, managed fragments, and referenced files.

### Certification Status

No external certification is asserted for `swamauri_metric_wasserstein` by this documentation migration. README conformance, example syntax, runtime tests, and protocol or security certification are distinct evidence scopes.

### Evidence

The [README standards CI](https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml) records mechanical documentation results for its tested commit. The [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/swamauri_metric_wasserstein/__init__.py) and example sources support the package-boundary description; external runtime behavior requires its own test evidence.

---

## FAQ

### Why

**Which replacement should I use?** Use the pseudometric for raw observations and the metric for canonical empirical distributions.

### How

**How do I start?** Install or synchronize the environment under Getting Started, follow the maintained example for `swamauri_metric_wasserstein`, and consult [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/swamauri_metric_wasserstein/__init__.py) for the exact types and signatures involved.

### When

**When should I validate an upgrade?** Recheck `swamauri_metric_wasserstein` whenever its source version, declared collaborators, configuration, or caller changes. Run relevant behavioral tests in addition to the README gate before promotion.

---

## Documentation and Related Packages

### More Documentation

The [repository contribution guide](https://github.com/swarmauri/swarmauri-sdk/blob/master/CONTRIBUTING.md), [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/swamauri_metric_wasserstein/__init__.py), and [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/pyproject.toml) provide the supporting context for `swamauri_metric_wasserstein`. The [README policy](https://github.com/groupsum/readme-standards/blob/master/docs/outline.md) defines the common document structure.

### Related Packages

- [swarmauri_base](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/20-bases/swarmauri_base/README.md): Reusable Swarmauri base classes, mixins, and dynamic Pydantic component models for composable intelligence infrastructure.
- [swarmauri_core](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/10-interfaces/swarmauri_core/README.md): Core interface contracts and shared types for Swarmauri composable intelligence infrastructure components.
- [Wasserstein pseudometric](../../40-standards/swarmauri_pseudometric_wasserstein) supplies the shared sample comparison.

### Project Links

<!-- readme-standards:begin project-links -->
- [pypi: swamauri_metric_wasserstein](https://pypi.org/project/swamauri_metric_wasserstein/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

If you want to contribute to swarmauri-sdk, read up on our
[guidelines for contributing](https://github.com/swarmauri/swarmauri-sdk/blob/master/contributing.md)
that will help you get started.

### Development Setup

Work from the `pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein` checkout. Synchronize its declared development environment with uv, then run the relevant package tests and `python -m pytest tests/unit/test_readme_sources.py`. The repository’s dedicated README job installs `readme-standards==0.1.6` without resolving unrelated runtime packages.

### Notes for Maintainers

Edit authored prose directly in this `swamauri_metric_wasserstein` README. Update source examples in `docs/readme/`, then run `readme-standards render --root . --write` from the package directory and review the diff. Required headings and generated blocks come from package-guide-v1.

---

## Governance

### Ownership and Decision Making

Changes to `swamauri_metric_wasserstein` follow the maintainer review process of [swarmauri/swarmauri-sdk](https://github.com/swarmauri/swarmauri-sdk) and its contribution guide. Author attribution remains in the [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/pyproject.toml); this README does not assign new publishing or administrative authority.

### Standards and Policies

`swamauri_metric_wasserstein` follows the versioned [package-guide-v1 outline](https://github.com/groupsum/readme-standards/blob/master/docs/outline.md). All fixed headings, hierarchy, order, separators, and package-specific branding are checked by CI; reviewers assess the accuracy and usefulness of authored claims.

### Lifecycle and Migration

- Preferred package: [swarmauri_pseudometric_wasserstein](../../40-standards/swarmauri_pseudometric_wasserstein) for vectors or raw observations. Replace WassersteinMetric with WassersteinPseudometric.
- For distribution equality, use [swarmauri_metric_wasserstein](../../40-standards/swarmauri_metric_wasserstein) and wrap each sample sequence in EmpiricalMeasure before calling WassersteinMetric.distance.
- Existing explicit imports remain available during migration. Only the corrected distributions register plugins.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/997_deprecated_pending_migration/swamauri_metric_wasserstein/NOTICE) for attribution.
<!-- readme-standards:end notices -->
