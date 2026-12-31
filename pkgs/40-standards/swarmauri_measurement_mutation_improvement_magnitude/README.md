# swarmauri_measurement_mutation_improvement_magnitude

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_measurement_mutation_improvement_magnitude</strong></p>
<p align="center">Mean primary utility change over beneficial parent-child pairs.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_measurement_mutation_improvement_magnitude/"><img alt="pypi: swarmauri_measurement_mutation_improvement_magnitude unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_measurement_mutation_improvement_magnitude%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_mutation_improvement_magnitude/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_mutation_improvement_magnitude/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_mutation_improvement_magnitude/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_mutation_improvement_magnitude/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_mutation_improvement_magnitude/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_mutation_improvement_magnitude/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_measurement_mutation_improvement_magnitude/"><img alt="pypi downloads: swarmauri_measurement_mutation_improvement_magnitude: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_measurement_mutation_improvement_magnitude%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_mutation_improvement_magnitude/README.md"><img alt="README hits: swarmauri_measurement_mutation_improvement_magnitude" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_measurement_mutation_improvement_magnitude/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_mutation_improvement_magnitude/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_mutation_improvement_magnitude/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Mean primary utility change over beneficial parent-child pairs.

### Why This Package

Use this component when you need the measurement mutation improvement magnitude operation independently of the execution platform.

### When to Use

Supply the observations in review order. An unavailable estimate returns None rather than a fabricated zero.

### Features

- Exposes MutationImprovementMagnitudeMeasurement through SDK discovery.
- Supports direct use with reviewed observations.

### Non-Goals

The caller supplies observations. The component does not execute project code or discover the population.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. For this unreleased package, use the workspace checkout with its matching base package. Run the examples from the package directory with the development dependencies installed.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_measurement_mutation_improvement_magnitude` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_measurement_mutation_improvement_magnitude` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_measurement_mutation_improvement_magnitude` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_measurement_mutation_improvement_magnitude
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_mutation_improvement_magnitude/docs/readme/quick_start.py).

```python
from swarmauri_measurement_mutation_improvement_magnitude import (
    MutationImprovementMagnitudeMeasurement,
)
from swarmauri_base.fitness.records import Fitness, Objective
from swarmauri_base.fitness.population import Scored, Study


def row(k, v):
    return Scored(
        k,
        Fitness((Objective("score", "points"),), (v,)),
        cost=1,
        parents=() if k == "a" else ("a",),
    )


study = Study(
    (row("a", 1), row("b", 2)),
    ("b",),
    (1, 2),
    (0,),
    (
        (frozenset(), 0),
        (frozenset("a"), 0),
        (frozenset("b"), 0),
        (frozenset("ab"), 1),
    ),
    ("a", "b"),
    ((True, False),),
    2,
)
print(MutationImprovementMagnitudeMeasurement().calculate(study) is not None)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints `True`.

---

## Usage

### Common Workflows

The second example uses the installed component directly.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_mutation_improvement_magnitude/docs/readme/usage.py).

```python
from swarmauri_measurement_mutation_improvement_magnitude import (
    MutationImprovementMagnitudeMeasurement,
)
from swarmauri_base.fitness.records import Fitness, Objective
from swarmauri_base.fitness.population import Scored, Study


def row(k, v):
    return Scored(
        k,
        Fitness((Objective("score", "points"),), (v,)),
        cost=1,
        parents=() if k == "a" else ("a",),
    )


study = Study(
    (row("a", 1), row("b", 2)),
    ("b",),
    (1, 2),
    (0,),
    (
        (frozenset(), 0),
        (frozenset("a"), 0),
        (frozenset("b"), 0),
        (frozenset("ab"), 1),
    ),
    ("a", "b"),
    ((True, False),),
    2,
)
print(MutationImprovementMagnitudeMeasurement().calculate(study) is not None)
```
<!-- readme-standards:end example.usage -->

### Configuration

Keep the objective definitions fixed across comparable runs.

### Error Handling

Check the observation schema and population on ValueError or TypeError. Never replace missing evidence with a passing observation.

### Best Practices

Keep criterion IDs, units and reference versions stable across comparisons.

---

## Package Boundary

### What It Owns

This package exposes MutationImprovementMagnitudeMeasurement as an independently loadable component.

### Public API and Import Surfaces

Import MutationImprovementMagnitudeMeasurement from `swarmauri_measurement_mutation_improvement_magnitude`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.measurements` → `MutationImprovementMagnitudeMeasurement` → `swarmauri_measurement_mutation_improvement_magnitude:MutationImprovementMagnitudeMeasurement`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

Supply observed identifiers and expectations directly. No model credentials are needed.

### Protocol Consumers

Use the maintained examples to connect this component to an application.

### Extensions

Collect the observations from your own project checks before invoking the component.

---

## Operations and Readiness

### Operational Requirements

Evaluate trusted inputs in memory. The examples run offline.

### Health and Observability

Record the population size and unit along with each result.

### Security and Resource Limits

Bound the input size and avoid logging confidential values.

### Compatibility

Use Python 3.11 through 3.15 and the matching workspace contracts.

---

## Verification

### Tests

From `pkgs/`, run `uv run --package swarmauri_measurement_mutation_improvement_magnitude --directory 40-standards/swarmauri_measurement_mutation_improvement_magnitude pytest`.

### Certification Status

No external certification is claimed.

### Evidence

[Executable examples](tests/unit/test_readme_sources.py) cover both documented paths.

---

## FAQ

### Why

Separating this component allows reuse with independent tasks.

### How

Run both examples with the local swarmauri_measurement_mutation_improvement_magnitude installation and compare their outputs with the documented values.

### When

Choose a reference population before evaluating changes.

---

## Documentation and Related Packages

### More Documentation

Read the [implementation](swarmauri_measurement_mutation_improvement_magnitude/MutationImprovementMagnitudeMeasurement.py) for dispatch details.

### Related Packages

The matching `swarmauri_core` and `swarmauri_base` workspace packages provide contracts and component bases.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_measurement_mutation_improvement_magnitude](https://pypi.org/project/swarmauri_measurement_mutation_improvement_magnitude/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Add a unit test for each change in behavior and run both examples.

### Development Setup

From `pkgs/`, run `uv sync --package swarmauri_measurement_mutation_improvement_magnitude`.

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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_mutation_improvement_magnitude/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_mutation_improvement_magnitude/NOTICE) for attribution.
<!-- readme-standards:end notices -->
