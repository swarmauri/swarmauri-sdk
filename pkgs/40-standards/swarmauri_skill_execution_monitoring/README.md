# swarmauri_skill_execution_monitoring

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_skill_execution_monitoring</strong></p>
<p align="center">Observe checkpoint progress and surface actionable blockers.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_skill_execution_monitoring/"><img alt="pypi: swarmauri_skill_execution_monitoring unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_skill_execution_monitoring%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_execution_monitoring/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_execution_monitoring/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_execution_monitoring/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_execution_monitoring/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_execution_monitoring/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_execution_monitoring/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_skill_execution_monitoring/"><img alt="pypi downloads: swarmauri_skill_execution_monitoring: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_skill_execution_monitoring%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_execution_monitoring/README.md"><img alt="README hits: swarmauri_skill_execution_monitoring" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_skill_execution_monitoring/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_execution_monitoring/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_execution_monitoring/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Observe checkpoint progress and surface actionable blockers.

### Why This Package

Compare the latest checkpoint and revision with the last observation.

### When to Use

Choose `ExecutionMonitoringSkill` when your host supplies the packaged skill instructions.

### Features

- Observe checkpoint progress and surface actionable blockers.
- Compare the latest checkpoint and revision with the last observation.
- Load the package through its public Python import.

### Non-Goals

The caller owns identity verification, retries and durable deduplication.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. For this unreleased package, use the workspace checkout with its matching base package. Run the examples from the package directory with the development dependencies installed.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_skill_execution_monitoring` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_skill_execution_monitoring` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_skill_execution_monitoring` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_skill_execution_monitoring
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_execution_monitoring/docs/readme/quick_start.py).

```python
from swarmauri_skill_execution_monitoring import ExecutionMonitoringSkill

skill = ExecutionMonitoringSkill.from_default()
print(skill.name)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The first example prints `execution-monitoring`. The usage example ends with `monitor, progress, checkpoint, status`.

---

## Usage

### Common Workflows

Compare the latest checkpoint and revision with the last observation. Distinguish ready, running, waiting and terminal work. Report unresolved approvals and failed steps separately. Avoid replaying uncertain effects. Include the task identifier and the next safe action in the progress report.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_execution_monitoring/docs/readme/usage.py).

```python
from swarmauri_skill_execution_monitoring import ExecutionMonitoringSkill

skill = ExecutionMonitoringSkill.from_default()
print(skill.instructions)
print(skill.metadata["triggers"])
```
<!-- readme-standards:end example.usage -->

### Configuration

Configure `ExecutionMonitoringSkill` using the packaged skill instructions. Keep authority in the host application.

### Error Handling

Treat missing or invalid skill resources as a configuration error. The instructions grant no permissions.

### Best Practices

Keep credentials outside prompts and use host-defined operation limits.

---

## Package Boundary

### What It Owns

Observe checkpoint progress and surface actionable blockers.

### Public API and Import Surfaces

Import `ExecutionMonitoringSkill` from `swarmauri_skill_execution_monitoring`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.skills` → `ExecutionMonitoringSkill` → `swarmauri_skill_execution_monitoring:ExecutionMonitoringSkill`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The loader reads a Markdown resource from the installed distribution. It requires no injected tools.

### Protocol Consumers

Use the maintained examples to connect this component to an application.

### Extensions

A host can use the trigger metadata to select instructions before constructing a decision observation.

---

## Operations and Readiness

### Operational Requirements

Load the packaged Markdown via importlib.resources. The loader runs synchronously and needs no model credentials.

### Health and Observability

Track decisions by task ID. Keep document contents and credentials out of logs.

### Security and Resource Limits

The host authenticates the actor and authorizes task access before dispatch. Limit payload size and runtime in the host.

### Compatibility

Use Python 3.11 through 3.15 and the matching workspace contracts.

---

## Verification

### Tests

From `pkgs/`, run `uv run --package swarmauri_skill_execution_monitoring --directory 40-standards/swarmauri_skill_execution_monitoring pytest`.

### Certification Status

No external certification is claimed.

### Evidence

[Executable examples](tests/unit/test_readme_sources.py) cover both documented paths.

---

## FAQ

### Why

Observe checkpoint progress and surface actionable blockers.

### How

Call `ExecutionMonitoringSkill.from_default()` and pass the instance in the execution agent’s `skills` tuple. Providers receive the instructions in their observation. Rule functions decide how to use them.

### When

Use direct construction when the application knows its execution strategy.

---

## Documentation and Related Packages

### More Documentation

Read the [implementation](swarmauri_skill_execution_monitoring/ExecutionMonitoringSkill.py) for dispatch details.

### Related Packages

The matching `swarmauri_core` and `swarmauri_base` workspace packages provide contracts and component bases.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_skill_execution_monitoring](https://pypi.org/project/swarmauri_skill_execution_monitoring/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Add a unit test for each change in behavior and run both examples.

### Development Setup

From `pkgs/`, run `uv sync --package swarmauri_skill_execution_monitoring`.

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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_execution_monitoring/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_execution_monitoring/NOTICE) for attribution.
<!-- readme-standards:end notices -->
