# swarmauri_plugin_review_bench

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_plugin_review_bench</strong></p>
<p align="center">Replay verified development outcomes and score matched trials with isolated local execution.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_plugin_review_bench/"><img alt="pypi: swarmauri_plugin_review_bench unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_plugin_review_bench%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/60-plugins/swarmauri_plugin_review_bench/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/60-plugins/swarmauri_plugin_review_bench/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/60-plugins/swarmauri_plugin_review_bench/pyproject.toml"><img alt="Layer: plugins" src="https://img.shields.io/static/v1?label=Layer&amp;message=plugins&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/60-plugins/swarmauri_plugin_review_bench/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/60-plugins/swarmauri_plugin_review_bench/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/60-plugins/swarmauri_plugin_review_bench/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_plugin_review_bench/"><img alt="pypi downloads: swarmauri_plugin_review_bench: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_plugin_review_bench%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/60-plugins/swarmauri_plugin_review_bench/README.md"><img alt="README hits: swarmauri_plugin_review_bench" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/60-plugins/swarmauri_plugin_review_bench/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/60-plugins/swarmauri_plugin_review_bench/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/60-plugins/swarmauri_plugin_review_bench/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Replay verified development outcomes and score matched trials with isolated local execution.

### Why This Package

Use ReviewBenchPlugin to replay verified development outcomes and score matched trials with isolated local execution.

### When to Use

Use this provider when you need reproducible results from explicit inputs.

### Features


Use `swarmauri-review-bench replay` for offline branch selection.
Run `swarmauri-review-bench simulate task.json --ledger trial.sqlite` with a new file and this task.

```json
{"goal":"Check API","roles":["candidate_a","candidate_b","reconcile"],"actions":[{"category":"api","item":"x","severity":"verify"}]}
```

Use `compare` for JSON sessions or `report` for sessions and labeled cases.
Specify the preregistered --tasks and --repeats counts. Only `run` starts a
local model. Supply trusted --runtime and --checkpoint directories. The
isolated worker uses a persistent home ledger and denies repeat attempts.
The full request including framing is limited to 600 input and 400 output
tokens per session, including the reconciliation call.


- Replay verified development outcomes and score matched trials with isolated local execution.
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
`swarmauri_plugin_review_bench` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_plugin_review_bench` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_plugin_review_bench` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_plugin_review_bench
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/60-plugins/swarmauri_plugin_review_bench/docs/readme/quick_start.py).

```python
from swarmauri_plugin_review_bench import ReviewBenchPlugin

print(ReviewBenchPlugin().replay()["routed"][-1])
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints `40`.

---

## Usage

### Common Workflows

The second example prints `102`.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/60-plugins/swarmauri_plugin_review_bench/docs/readme/usage.py).

```python
from swarmauri_plugin_review_bench import ReviewBenchPlugin

print(ReviewBenchPlugin().replay()["routed"][1])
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

ReviewBenchPlugin owns the calculation. Callers select the input population and decide how to act on the result.

### Public API and Import Surfaces

Import ReviewBenchPlugin from `swarmauri_plugin_review_bench`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `console_scripts` → `swarmauri-review-bench` → `swarmauri_plugin_review_bench.ReviewBenchPlugin:main`
- `swarmauri.plugins` → `ReviewBenchPlugin` → `swarmauri_plugin_review_bench:ReviewBenchPlugin`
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

From `pkgs/`, run `uv run --package swarmauri_plugin_review_bench --directory 60-plugins/swarmauri_plugin_review_bench pytest`.

### Certification Status

No external certification is claimed.

### Evidence

[Executable examples](tests/unit/test_readme_sources.py) cover both documented paths.

---

## FAQ

### Why

The ReviewBenchPlugin provider can be tested independently of the application using it.

### How

Run both examples with the local swarmauri_plugin_review_bench installation and compare their outputs with the documented values.

### When

Check the inputs and evidence before comparing results.

---

## Documentation and Related Packages

### More Documentation

Read the [implementation](swarmauri_plugin_review_bench/ReviewBenchPlugin.py) for dispatch details.

### Related Packages

The matching `swarmauri_core` and `swarmauri_base` workspace packages provide contracts and component bases.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_plugin_review_bench](https://pypi.org/project/swarmauri_plugin_review_bench/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Add a unit test for each change in behavior and run both examples.

### Development Setup

From `pkgs/`, run `uv sync --package swarmauri_plugin_review_bench`.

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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/60-plugins/swarmauri_plugin_review_bench/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/60-plugins/swarmauri_plugin_review_bench/NOTICE) for attribution.
<!-- readme-standards:end notices -->
