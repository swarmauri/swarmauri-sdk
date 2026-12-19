# swarmauri_evaluator_package_readiness

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_evaluator_package_readiness</strong></p>
<p align="center">Inspect SDK package declarations, workspace membership and evidence without executing package code.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_evaluator_package_readiness/"><img alt="pypi: swarmauri_evaluator_package_readiness unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_evaluator_package_readiness%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_package_readiness/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_package_readiness/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_package_readiness/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_package_readiness/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_package_readiness/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_package_readiness/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_evaluator_package_readiness/"><img alt="pypi downloads: swarmauri_evaluator_package_readiness: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_evaluator_package_readiness%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_package_readiness/README.md"><img alt="README hits: swarmauri_evaluator_package_readiness" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_evaluator_package_readiness/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_package_readiness/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_package_readiness/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Inspect SDK package declarations, workspace membership and evidence without executing package code.

### Why This Package

A review must distinguish missing artifacts from unavailable evidence.

### When to Use

Review a local SDK change before accepting it.

### Features

- Check files, exports and registrations.
- Distinguish missing and unverified evidence.
- Identify the snapshot by content digest.

### Non-Goals

The review never executes the inspected package. Validate behavior independently.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. For this unreleased package, use the workspace checkout with its matching base package. Run the examples from the package directory with the development dependencies installed.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_evaluator_package_readiness` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_evaluator_package_readiness` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_evaluator_package_readiness` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_evaluator_package_readiness
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_package_readiness/docs/readme/quick_start.py).

```python
from tempfile import TemporaryDirectory
from pathlib import Path
from swarmauri_evaluator_package_readiness import (
    PackageReadinessEvaluator,
    PackageReview,
)

with TemporaryDirectory() as folder:
    root = Path(folder)
    (root / "pyproject.toml").write_text(
        '[project]\nname="demo"', encoding="utf-8"
    )
    request = PackageReview(root=root, package=".", sdk=False)
    report = PackageReadinessEvaluator().evaluate(request)
    print(report.verdict)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The fixture lacks required files and prints blocked.

---

## Usage

### Common Workflows

Find the first missing file in a temporary package. The example prints file:README.md.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_package_readiness/docs/readme/usage.py).

```python
from tempfile import TemporaryDirectory
from pathlib import Path
from swarmauri_evaluator_package_readiness import (
    PackageReadinessEvaluator,
    PackageReview,
)

with TemporaryDirectory() as folder:
    root = Path(folder)
    (root / "pyproject.toml").write_text(
        '[project]\nname="demo"', encoding="utf-8"
    )
    request = PackageReview(root=root, package=".", sdk=False)
    report = PackageReadinessEvaluator().evaluate(request)
    print(
        next(
            row.criterion.id
            for row in report.children
            if row.outcome == "fail"
        )
    )
```
<!-- readme-standards:end example.usage -->

### Configuration

Use a trusted local root and a relative package path. Describe required public entries explicitly. Inferred facade mappings are advisory. A key cannot be both public and private.

### Error Handling

Check the verdict and each reason. Correct invalid paths before retrying.

### Best Practices

Tie evidence to the reviewed revision. Recheck after every change.

---

## Package Boundary

### What It Owns

The evaluator binds each finding to the reviewed files and policy. It separates missing declarations from unavailable validation evidence.

### Public API and Import Surfaces

Import PackageReadinessEvaluator and PackageReview from swarmauri_evaluator_package_readiness.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.evaluators` → `PackageReadinessEvaluator` → `swarmauri_evaluator_package_readiness:PackageReadinessEvaluator`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The caller supplies review scope and evidence.

### Protocol Consumers

Use the maintained examples to connect this component to an application.

### Extensions

Adopt an explicit policy before treating an inferred expectation as mandatory.

---

## Operations and Readiness

### Operational Requirements

Use a readable checkout. No model credentials are needed.

### Health and Observability

Record revision, verdict and unknown outcomes for each review.

### Security and Resource Limits

Keep repository paths within the trusted root and inspect only necessary files.

### Compatibility

Use Python 3.11 through 3.15 and the matching workspace contracts.

---

## Verification

### Tests

From `pkgs/`, run `uv run --package swarmauri_evaluator_package_readiness --directory 40-standards/swarmauri_evaluator_package_readiness pytest`.

### Certification Status

No external certification is claimed.

### Evidence

[Executable examples](tests/unit/test_readme_sources.py) cover both documented paths.

---

## FAQ

### Why

An incomplete review must remain visible even when individual checks pass.

### How

Pass a PackageReview to evaluate and inspect the resulting children.

### When

Recheck whenever the package or its verification evidence changes.

---

## Documentation and Related Packages

### More Documentation

Read the [implementation](swarmauri_evaluator_package_readiness/PackageReadinessEvaluator.py) for dispatch details.

### Related Packages

The matching `swarmauri_core` and `swarmauri_base` workspace packages provide contracts and component bases.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_evaluator_package_readiness](https://pypi.org/project/swarmauri_evaluator_package_readiness/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Add a unit test for each change in behavior and run both examples.

### Development Setup

From `pkgs/`, run `uv sync --package swarmauri_evaluator_package_readiness`.

### Notes for Maintainers

Update the Python sources under `docs/readme` before rendering the guide.

---

## Governance

### Ownership and Decision Making

Swarmauri SDK maintainers review changes to the public component contract.

### Standards and Policies

Follow the [package README policy](../../../tools/readme/POLICY.md).

### Lifecycle and Migration

Version 0.1.0 is under development. Use the local checkout before publication.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_package_readiness/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_package_readiness/NOTICE) for attribution.
<!-- readme-standards:end notices -->
