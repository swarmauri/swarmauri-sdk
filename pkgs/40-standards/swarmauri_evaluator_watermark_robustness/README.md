# swarmauri_evaluator_watermark_robustness

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_evaluator_watermark_robustness</strong></p>
<p align="center">Evaluate watermark robustness observations against explicit thresholds.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_evaluator_watermark_robustness/"><img alt="pypi: swarmauri_evaluator_watermark_robustness unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_evaluator_watermark_robustness%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_watermark_robustness/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_watermark_robustness/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_watermark_robustness/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_watermark_robustness/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_watermark_robustness/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_watermark_robustness/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_evaluator_watermark_robustness/"><img alt="pypi downloads: swarmauri_evaluator_watermark_robustness: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_evaluator_watermark_robustness%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_watermark_robustness/README.md"><img alt="README hits: swarmauri_evaluator_watermark_robustness" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_evaluator_watermark_robustness/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_watermark_robustness/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_watermark_robustness/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Evaluate watermark robustness observations against explicit thresholds.

### Why This Package

Accepted keys are original, metadata, png, jpeg85, jpeg70, half, three_quarters, rotate90, mirror, crop75, offset75, unaligned75, vertical75, half_jpeg85, crop75_jpeg70, rotate90_jpeg85, rotate90_half_jpeg85, crop75_resize75_jpeg85, rotate5_jpeg85, blur_jpeg85, perspective_jpeg85, screenshot_jpeg85, rotation_screenshot_jpeg85, blur_screenshot_jpeg85, browser_screenshot, screenshot, rotation, blur, noise, perspective, recovery, bit_error_rate, symbol_error_rate, error_correction_rate, maximum_payload, bits_per_pixel, repeatability, cross_platform. Maximum limits apply to bit_error_rate, symbol_error_rate. All other limits are inclusive minima. Default thresholds are {'recovery': 0.95}.

### When to Use

Use WatermarkRobustnessEvaluator for a fixed robustness protocol when comparing watermark providers or revisions.

### Features

- Evaluate watermark robustness observations against explicit thresholds.
- Preserve unknown outcomes when required observations are unavailable.

### Non-Goals

The caller defines the population and records the evidence. This component does not select a deployment policy.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. For this unreleased package, use the workspace checkout with its matching base package. Run the examples from the package directory with the development dependencies installed.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_evaluator_watermark_robustness` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_evaluator_watermark_robustness` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_evaluator_watermark_robustness` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_evaluator_watermark_robustness
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_watermark_robustness/docs/readme/quick_start.py).

```python
from swarmauri_evaluator_watermark_robustness import (
    WatermarkRobustnessEvaluator,
)

policy = WatermarkRobustnessEvaluator(thresholds={"original": 0.5})
result = policy.evaluate({"original": 0.5})
assert result.status == "pass"
print(result.status)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The first example checks the documented input and prints the computed decision.

---

## Usage

### Common Workflows

The second example checks a different observation using the same component contract.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_watermark_robustness/docs/readme/usage.py).

```python
from swarmauri_evaluator_watermark_robustness import (
    WatermarkRobustnessEvaluator,
)

policy = WatermarkRobustnessEvaluator(thresholds={"original": 0.5})
result = policy.evaluate({"original": 0.0})
assert result.status == "fail"
print(result.status)
```
<!-- readme-standards:end example.usage -->

### Configuration

Use evaluate with a mapping. Read status and individual checks from the result.

### Error Handling

Check the observation schema and population on ValueError or TypeError. Never replace missing evidence with a passing observation.

### Best Practices

Keep criterion IDs, units and reference versions stable across comparisons.

---

## Package Boundary

### What It Owns

WatermarkRobustnessEvaluator owns the threshold decision and evidence status.

### Public API and Import Surfaces

Import WatermarkRobustnessEvaluator from `swarmauri_evaluator_watermark_robustness`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.evaluators` → `WatermarkRobustnessEvaluator` → `swarmauri_evaluator_watermark_robustness:WatermarkRobustnessEvaluator`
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

From `pkgs/`, run `uv run --package swarmauri_evaluator_watermark_robustness --directory 40-standards/swarmauri_evaluator_watermark_robustness pytest`.

### Certification Status

No external certification is claimed.

### Evidence

[Executable examples](tests/unit/test_readme_sources.py) cover both documented paths.

---

## FAQ

### Why

Separate observations and decisions so the same evidence can support different acceptance policies.

### How

Run both examples with the local swarmauri_evaluator_watermark_robustness installation and compare their outputs with the documented values.

### When

Choose a reference population before evaluating changes.

---

## Documentation and Related Packages

### More Documentation

Read the [implementation](swarmauri_evaluator_watermark_robustness/WatermarkRobustnessEvaluator.py) for dispatch details.

### Related Packages

The matching `swarmauri_core` and `swarmauri_base` workspace packages provide contracts and component bases.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_evaluator_watermark_robustness](https://pypi.org/project/swarmauri_evaluator_watermark_robustness/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Add a unit test for each change in behavior and run both examples.

### Development Setup

From `pkgs/`, run `uv sync --package swarmauri_evaluator_watermark_robustness`.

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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_watermark_robustness/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_evaluator_watermark_robustness/NOTICE) for attribution.
<!-- readme-standards:end notices -->
