# swarmauri_measurement_watermark

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_measurement_watermark</strong></p>
<p align="center">Measure exact watermark recovery, false detections and RGB image fidelity.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_measurement_watermark/"><img alt="pypi: swarmauri_measurement_watermark unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_measurement_watermark%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_watermark/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_watermark/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_watermark/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_watermark/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_watermark/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_watermark/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_measurement_watermark/"><img alt="pypi downloads: swarmauri_measurement_watermark: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_measurement_watermark%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_watermark/README.md"><img alt="README hits: swarmauri_measurement_watermark" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_measurement_watermark/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_watermark/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_watermark/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Measure exact watermark recovery, false detections and RGB image fidelity.

### Why This Package

Score each transformation independently. Count incorrect payloads as recovery failures and any decoded payload on a clean control as a false positive.

The combined API delegates each calculation to its standalone package. For a smaller install, select a single component such as `swarmauri_measurement_psnr` or `swarmauri_measurement_payloadrecovery`. See the [measurement and evaluator catalog](../../../tools/watermarks/METRICS.md) for the full list.

### When to Use

Use WatermarkMeasurement in an image provenance pipeline to measure exact watermark recovery, false detections and RGB image fidelity.

### Features

- Measure exact watermark recovery, false detections and RGB image fidelity.
- Compare RGB images using PSNR in dB and channel-averaged SSIM.

### Non-Goals

A recovered identifier alone cannot authenticate the image or establish ownership.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. For this unreleased package, use the workspace checkout with its matching base package. Run the examples from the package directory with the development dependencies installed.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_measurement_watermark` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_measurement_watermark` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_measurement_watermark` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_measurement_watermark
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_watermark/docs/readme/quick_start.py).

```python
from swarmauri_measurement_watermark import WatermarkMeasurement

print(WatermarkMeasurement().recovery([(b"id", b"id"), (b"id", None)]))
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints `0.5`.

---

## Usage

### Common Workflows

The second example prints `1.0`.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_watermark/docs/readme/usage.py).

```python
from swarmauri_measurement_watermark import WatermarkMeasurement

print(WatermarkMeasurement().false_positive([b"unexpected"]))
```
<!-- readme-standards:end example.usage -->

### Configuration

Call recovery with (expected, extracted) pairs and false_positive with clean extractions. Call quality with two matching RGB images and psnr or ssim.

For visible overlays call `visible_scores(original, marked)` with matching RGB images. The result includes `coverage` (fraction of changed pixels), `strong_coverage` (fraction with a change of at least 16 in any color channel), and `mean_delta` (mean absolute change in RGB levels across the changed pixels). These are signal measurements. They do not establish whether a human can read the mark. Call the component with `metric` and a pair in `data` to record a single score.

### Error Handling

Check the observation schema and population on ValueError or TypeError. Never replace missing evidence with a passing observation.

### Best Practices

Keep criterion IDs, units and reference versions stable across comparisons.

---

## Package Boundary

### What It Owns

The measurement computes per-condition rates and image scores. Callers choose the dataset and thresholds.

### Public API and Import Surfaces

Import WatermarkMeasurement from `swarmauri_measurement_watermark`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.measurements` → `WatermarkMeasurement` → `swarmauri_measurement_watermark:WatermarkMeasurement`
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

Use nonempty trial sets and RGB images at least seven pixels per side for SSIM. PSNR is infinite for identical pixels.

### Health and Observability

Record the population size and unit along with each result.

### Security and Resource Limits

Bound the input size and avoid logging confidential values.

### Compatibility

Use Python 3.11 through 3.15 and the matching workspace contracts.

---

## Verification

### Tests

From `pkgs/`, run `uv run --package swarmauri_measurement_watermark --directory 40-standards/swarmauri_measurement_watermark pytest`.

### Certification Status

No external certification is claimed.

### Evidence

[Executable examples](tests/unit/test_readme_sources.py) cover both documented paths.

---

## FAQ

### Why

The payload travels in pixel values, so a metadata-only edit can preserve it.

### How

Run both examples with the local swarmauri_measurement_watermark installation and compare their outputs with the documented values.

### When

Choose a reference population before evaluating changes.

---

## Documentation and Related Packages

### More Documentation

Read the [implementation](swarmauri_measurement_watermark/WatermarkMeasurement.py) for dispatch details.

### Related Packages

The matching `swarmauri_core` and `swarmauri_base` workspace packages provide contracts and component bases.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_measurement_watermark](https://pypi.org/project/swarmauri_measurement_watermark/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Add a unit test for each change in behavior and run both examples.

### Development Setup

From `pkgs/`, run `uv sync --package swarmauri_measurement_watermark`.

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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_watermark/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_measurement_watermark/NOTICE) for attribution.
<!-- readme-standards:end notices -->
