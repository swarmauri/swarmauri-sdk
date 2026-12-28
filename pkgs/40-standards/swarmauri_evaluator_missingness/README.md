# swarmauri_evaluator_missingness

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_evaluator_missingness</strong></p>
<p align="center">Measure missing data, work and package expectations against aligned reference rates.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_evaluator_missingness/"><img alt="pypi: swarmauri_evaluator_missingness unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_evaluator_missingness%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_missingness/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_missingness/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_missingness/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_missingness/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_missingness/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_missingness/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_evaluator_missingness/"><img alt="pypi downloads: swarmauri_evaluator_missingness: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_evaluator_missingness%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_missingness/README.md"><img alt="README hits: swarmauri_evaluator_missingness" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_evaluator_missingness/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_missingness/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_missingness/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Find missing cells, unmet requirements, absent evidence, unfinished steps and gaps in SDK packages.

### Why This Package

Two batches can have the same fraction of missing cells while different fields are affected. Compare the per-item rates to detect that change.

### When to Use

Run a check before accepting a dataset, reviewing a task or releasing a package.

### Features

- Identify missing cells by field and zero-based row position.
- Track requirements, evidence and steps independently.
- Inspect package files and declared Python entry points without importing code.
- Compare rates with Euclidean distance and Jensen-Shannon divergence.

### Non-Goals

The caller verifies evidence quality and implementation behavior. The agent checks presence only.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. For this unreleased package, use the workspace checkout with its matching base package. Run the examples from the package directory with the development dependencies installed.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_evaluator_missingness` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_evaluator_missingness` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_evaluator_missingness` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_evaluator_missingness
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_missingness/docs/readme/quick_start.py).

```python
from swarmauri_evaluator_missingness import DataCheck, MissingnessEvaluator

agent = MissingnessEvaluator()
report = agent.evaluate(
    DataCheck(data=[{"id": 1, "email": "a@example.org"}, {"id": 2}])
)
print(report.gaps)
print(report.euclidean_distance, report.js_divergence_nats)
print(report.percentage)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The second record lacks email. The example prints that gap, a distance of 0.5, a divergence of about 0.108 nats and a missing percentage of 25.0.

---

## Usage

### Common Workflows

Pass a previous report’s `rates` as the baseline to measure change. The example supplies a missing test log, then checks a local package. It ends with `1 0`.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_missingness/docs/readme/usage.py).

```python
from pathlib import Path
from tempfile import TemporaryDirectory

from swarmauri_evaluator_missingness import (
    MissingnessEvaluator,
    PackageCheck,
    WorkCheck,
)

agent = MissingnessEvaluator()
work = agent.evaluate(
    WorkCheck(steps={"build"}, completed={"build"}, evidence={"test log"})
)
verified = agent.evaluate(
    WorkCheck(
        steps={"build"},
        completed={"build"},
        evidence={"test log"},
        supplied={"test log"},
        baseline=work.rates,
    )
)
print(
    verified.percentage,
    verified.euclidean_distance,
    verified.js_divergence_nats,
)

with TemporaryDirectory() as directory:
    root = Path(directory)
    (root / "README.md").write_text("# Example", encoding="utf-8")
    package = agent.evaluate(PackageCheck(root=root, files={"README.md"}))
    print(work.missing, package.missing)
```
<!-- readme-standards:end example.usage -->

### Configuration

For records, `fields` selects the exact expected columns. By default the agent uses all observed columns. Pandas nulls and absent keys count as missing. Empty strings and zero count as present. For packages, the default files are pyproject.toml, README.md, LICENSE and NOTICE. Supply `entry_points={"swarmauri.evaluators": {"ExampleAgent"}}` to check a named declaration.

### Error Handling

Empty scopes and mismatched baseline keys raise ValueError. Invalid TOML propagates a parse error when checking declarations.

### Best Practices

Compare matching scopes. Rates are fractions from 0 to 1. The default reference has zero missingness. A change can be an improvement or a regression, so inspect the rates alongside the scores.

---

## Package Boundary

### What It Owns

MissingnessMeasurement computes the percentage and column rates. EuclideanMetric measures distance between aligned rate vectors. For each item, KLDivergence compares each missing/present distribution to their midpoint. Averaging both directions and all items gives Jensen-Shannon divergence in nats, from zero to ln(2).

### Public API and Import Surfaces

Import MissingnessEvaluator, DataEvaluationRequest, WorkEvaluationRequest and PackageEvaluationRequest from swarmauri_evaluator_missingness.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.evaluators` → `MissingnessEvaluator` → `swarmauri_evaluator_missingness:MissingnessEvaluator`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

Supply observed identifiers and expectations directly. No model credentials are needed.

### Protocol Consumers

Use the maintained examples to connect this component to an application.

### Extensions

Map external task statuses to satisfied, supplied and completed identifiers before evaluation.

---

## Operations and Readiness

### Operational Requirements

Use a readable local package root for file checks. Data and work checks run in memory.

### Health and Observability

Track missing counts and rates along with the baseline used for each run.

### Security and Resource Limits

Choose trusted package roots. Limit batch size because each missing cell creates a gap record.

### Compatibility

Use Python 3.11 through 3.15 and the matching workspace contracts.

---

## Verification

### Tests

From `pkgs/`, run `uv run --package swarmauri_evaluator_missingness --directory 40-standards/swarmauri_evaluator_missingness pytest`.

### Certification Status

No external certification is claimed.

### Evidence

[Executable examples](tests/unit/test_readme_sources.py) cover both documented paths.

---

## FAQ

### Why

A single missing percentage hides which items changed.

### How

Call evaluate with a typed request. Use evaluate_detailed to inspect the evidence source and units.

### When

Use a historical reference to detect shifts and the default reference to measure distance from completeness.

---

## Documentation and Related Packages

### More Documentation

Read the [implementation](swarmauri_evaluator_missingness/MissingnessEvaluator.py) for dispatch details.

### Related Packages

The matching `swarmauri_core` and `swarmauri_base` workspace packages provide contracts and component bases.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_evaluator_missingness](https://pypi.org/project/swarmauri_evaluator_missingness/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Add a unit test for each change in behavior and run both examples.

### Development Setup

From `pkgs/`, run `uv sync --package swarmauri_evaluator_missingness`.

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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_missingness/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_missingness/NOTICE) for attribution.
<!-- readme-standards:end notices -->
