# swarmauri_tests_lean_proof

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_tests_lean_proof</strong></p>
<p align="center">Pytest plugin for Lean theorem audits and packaged proof sources.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_tests_lean_proof/"><img alt="pypi: swarmauri_tests_lean_proof unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_tests_lean_proof%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_lean_proof/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_lean_proof/pyproject.toml"><img alt="Python: &gt;=3.10,&lt;3.15" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.10%2C%3C3.15&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_lean_proof/pyproject.toml"><img alt="Layer: tests" src="https://img.shields.io/static/v1?label=Layer&amp;message=tests&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_lean_proof/README.md#lifecycle-and-migration"><img alt="Lifecycle: experimental" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=experimental&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_lean_proof/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_lean_proof/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_tests_lean_proof/"><img alt="pypi downloads: swarmauri_tests_lean_proof: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_tests_lean_proof%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_lean_proof/README.md"><img alt="README hits: swarmauri_tests_lean_proof" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/95-tests/swarmauri_tests_lean_proof/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_lean_proof/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_lean_proof/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

A pytest plugin for compiling Lean proofs, auditing named theorems, and checking proof sources in Python distributions.

### Why This Package

Use the same assertions across packages that ship Lean proofs.

### When to Use

Add the plugin to your development dependencies when a package ships Lean proof sources.

### Features

- Verify named Lean theorem audits against an axiom allowlist.
- Compare proof sources byte for byte with wheel and source distribution entries.
- Require Lean explicitly in CI and optionally prepare Lake dependencies and Mathlib cache.

### Non-Goals

Runtime numeric behavior is covered by the package's Python tests.

---

## Getting Started

### Prerequisites

Use Python 3.10 through 3.14. Proof checks use Lake and the proof project's pinned Lean toolchain. Artifact checks use uv.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_tests_lean_proof` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_tests_lean_proof` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_tests_lean_proof` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_tests_lean_proof
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_lean_proof/docs/readme/quick_start.py).

```python
from importlib.metadata import entry_points

assert any(
    plugin.name == "swarmauri_tests_lean_proof"
    for plugin in entry_points(group="pytest11")
)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The assertion succeeds when the installed package exposes its pytest entry point.

---

## Usage

### Common Workflows

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_lean_proof/docs/readme/usage.py).

```python
from pathlib import Path

import pytest


@pytest.mark.lean_proof
def test_metric_axioms(lean_proof, lean_project):
    package = Path(__file__).resolve().parent
    source = package / "example_metric" / "proofs" / "Metric.lean"
    lean_proof.compile(
        lean_project,
        source,
        theorems=("ExampleMetric.metric_axioms",),
    )


def test_proof_distribution(lean_proof, tmp_path):
    package = Path(__file__).resolve().parent
    source = package / "example_metric" / "proofs" / "Metric.lean"
    lean_proof.assert_distributions(package, (source,), tmp_path)
```
<!-- readme-standards:end example.usage -->

Place the example in your package tests and substitute your source file and fully qualified theorem names. Run `pytest --require-lean --prepare-lean` to run the full suite, including compilation and distribution checks. Use `-m lean_proof` to select just the compiler checks.

### Configuration

Use `--require-lean` to fail when Lake is unavailable. Use `--prepare-lean` to initialize Lake and fetch Mathlib cache for the proof imports. The `lean_project` fixture supplies the packaged Lake project. Use an explicit project path if your package pins a different Lean toolchain.

### Error Handling

Failures identify the missing theorem audit, rejected axiom, compiler output, or artifact path. Compilation tests skip when Lake is unavailable in ordinary pytest runs. Distribution checks can run with uv alone.

### Best Practices

Name the public theorems in each package's tests. Keep a pinned Lean project and pair theorem audits with runtime numerical tests.

---

## Package Boundary

### What It Owns

The pytest entry point, `lean_proof` and `lean_project` fixtures, and the pinned Lake project used by the SDK metrics.

### Public API and Import Surfaces

The `lean_proof` fixture exposes `compile` and `assert_distributions`. Import `LeanProofChecks` from `swarmauri_tests_lean_proof` for typing.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `pytest11` → `swarmauri_tests_lean_proof` → `swarmauri_tests_lean_proof`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The package depends on pytest. The proof checks invoke Lake and uv from the test environment.

### Protocol Consumers

The pytest entry point registers the fixture and command-line options.

### Extensions

Reuse the fixture with any Lake project and supply the proof sources and theorem names in your tests.

---

## Operations and Readiness

### Operational Requirements

Install Lean through Elan. The plugin ships a pinned Lake project and copies its configuration into a writable test cache before use.

### Health and Observability

Pytest reports compiler diagnostics and identifies missing audits or misplaced proof sources.

### Security and Resource Limits

Run Lean projects and package builds from sources you trust. Both tools execute project code.

### Compatibility

Version 0.1.0 declares Python 3.10 through 3.14.

---

## Verification

### Tests

Run `uv run --package swarmauri_tests_lean_proof pytest` from the package directory.

### Certification Status

Planning release.

### Evidence

Plugin tests cover theorem audit reporting, the missing-toolchain policy, and missing or altered distribution sources.

The source examples and package tests document the supported behavior.

---

## FAQ

### Why

Pytest plugin for Lean proofs and packaged proof sources.

### How

Run the source example under Getting Started.

### When

Re-run the proof tests when Lean sources, theorem names, the toolchain, or package data declarations change.

---

## Documentation and Related Packages

### More Documentation

See the [component source](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/95-tests/swarmauri_tests_lean_proof).

### Related Packages

See [swarmauri-core](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/10-interfaces/swarmauri_core) for interfaces and shared types.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_tests_lean_proof](https://pypi.org/project/swarmauri_tests_lean_proof/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

See the [contribution guide](https://github.com/swarmauri/swarmauri-sdk/blob/master/CONTRIBUTING.md).

### Development Setup

Use the SDK workspace to run package tests and the README examples.

### Notes for Maintainers

Update the fixture examples when changing its public API.

---

## Governance

### Ownership and Decision Making

The SDK maintainer review process applies.

### Standards and Policies

See the [README policy](https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md).

### Lifecycle and Migration

Planning version 0.1.0. Install from an SDK checkout until a release is available.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_lean_proof/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_lean_proof/NOTICE) for attribution.
<!-- readme-standards:end notices -->
