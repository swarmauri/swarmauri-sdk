# swarmauri_evaluator_candidate

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_evaluator_candidate</strong></p>
<p align="center">Evaluate candidate checks with revision-aware evidence and mandatory conditions.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_evaluator_candidate/"><img alt="pypi: swarmauri_evaluator_candidate unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_evaluator_candidate%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_candidate/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_candidate/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_candidate/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_candidate/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_candidate/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_candidate/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_evaluator_candidate/"><img alt="pypi downloads: swarmauri_evaluator_candidate: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_evaluator_candidate%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_candidate/README.md"><img alt="README hits: swarmauri_evaluator_candidate" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_evaluator_candidate/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_candidate/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_candidate/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Evaluate candidate checks with revision-aware evidence and mandatory conditions.

### Why This Package

Use CandidateEvaluator to evaluate candidate checks with revision-aware evidence and mandatory conditions.

### When to Use

Use this provider when you need reproducible results from explicit inputs.

### Features

- Evaluate candidate checks with revision-aware evidence and mandatory conditions.
- Use the public import shown below. The examples include complete inputs and expected output.

### Non-Goals

The caller supplies observations. The component does not execute project code or discover the population.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. For this unreleased package, use the workspace checkout with its matching base package. Run the examples from the package directory with the development dependencies installed.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_evaluator_candidate` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_evaluator_candidate` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_evaluator_candidate` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_evaluator_candidate
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_candidate/docs/readme/quick_start.py).

```python
from swarmauri_evaluator_candidate import CandidateEvaluator
from swarmauri_evaluationrecords_default import EvaluationContext, SubjectRef

from swarmauri_evaluationrecords_default.subjects import Candidate
from swarmauri_evaluationrecords_default import (
    CheckResult,
    Expectation,
    EvaluationObservation as Observation,
    Evidence,
)


ctx = EvaluationContext(SubjectRef("repo", "demo", "r1"), "files", "v1", "run")


def check(revision):
    evidence = Evidence("tests", revision, "pytest", "verified")
    row = CheckResult(
        Expectation("api", "pass", "tests"),
        "pass",
        "tests",
        Observation("pass", evidence),
    )
    return CandidateEvaluator().evaluate(Candidate(ctx, (row,)))


print(check("r1").verdict)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints `ready`.

---

## Usage

### Common Workflows

The second example prints `indeterminate`.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_candidate/docs/readme/usage.py).

```python
from swarmauri_evaluator_candidate import CandidateEvaluator
from swarmauri_evaluationrecords_default import EvaluationContext, SubjectRef

from swarmauri_evaluationrecords_default.subjects import Candidate
from swarmauri_evaluationrecords_default import (
    CheckResult,
    Expectation,
    EvaluationObservation as Observation,
    Evidence,
)


ctx = EvaluationContext(SubjectRef("repo", "demo", "r1"), "files", "v1", "run")


def check(revision):
    evidence = Evidence("tests", revision, "pytest", "verified")
    row = CheckResult(
        Expectation("api", "pass", "tests"),
        "pass",
        "tests",
        Observation("pass", evidence),
    )
    return CandidateEvaluator().evaluate(Candidate(ctx, (row,)))


print(check("r0").verdict)
```
<!-- readme-standards:end example.usage -->

### Configuration

Use the public import shown below. The examples include complete inputs and expected output.

### Error Handling

Check the observation schema and population on ValueError or TypeError. Never replace missing evidence with a passing observation.

### Best Practices

Keep criterion IDs, units and reference versions stable across comparisons.

---

## Package Boundary

### What It Owns

CandidateEvaluator owns the calculation. Callers select the input population and decide how to act on the result.

### Public API and Import Surfaces

Import CandidateEvaluator from `swarmauri_evaluator_candidate`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.evaluators` → `CandidateEvaluator` → `swarmauri_evaluator_candidate:CandidateEvaluator`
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

From `pkgs/`, run `uv run --package swarmauri_evaluator_candidate --directory 40-standards/swarmauri_evaluator_candidate pytest`.

### Certification Status

No external certification is claimed.

### Evidence

[Executable examples](tests/unit/test_readme_sources.py) cover both documented paths.

---

## FAQ

### Why

The CandidateEvaluator provider can be tested independently of the application using it.

### How

Run both examples with the local swarmauri_evaluator_candidate installation and compare their outputs with the documented values.

### When

Check the inputs and evidence before comparing results.

---

## Documentation and Related Packages

### More Documentation

Read the [implementation](swarmauri_evaluator_candidate/CandidateEvaluator.py) for dispatch details.

### Related Packages

The matching `swarmauri_core` and `swarmauri_base` workspace packages provide contracts and component bases.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_evaluator_candidate](https://pypi.org/project/swarmauri_evaluator_candidate/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Add a unit test for each change in behavior and run both examples.

### Development Setup

From `pkgs/`, run `uv sync --package swarmauri_evaluator_candidate`.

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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_candidate/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_candidate/NOTICE) for attribution.
<!-- readme-standards:end notices -->
