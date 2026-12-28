# swarmauri-demo-attenuating-delegation

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri-demo-attenuating-delegation</strong></p>
<p align="center">Exercise grant attenuation with ephemeral keys and SQLite stores.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri-demo-attenuating-delegation/"><img alt="pypi: swarmauri-demo-attenuating-delegation unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri-demo-attenuating-delegation%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_attenuating_delegation/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_attenuating_delegation/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_attenuating_delegation/pyproject.toml"><img alt="Layer: demos" src="https://img.shields.io/static/v1?label=Layer&amp;message=demos&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_attenuating_delegation/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_attenuating_delegation/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_attenuating_delegation/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri-demo-attenuating-delegation/"><img alt="pypi downloads: swarmauri-demo-attenuating-delegation: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri-demo-attenuating-delegation%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_attenuating_delegation/README.md"><img alt="README hits: swarmauri-demo-attenuating-delegation" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/90-demos/swarmauri_demo_attenuating_delegation/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_attenuating_delegation/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_attenuating_delegation/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Exercise grant attenuation with ephemeral keys and SQLite stores.

From this directory, run

```sh
uv run --locked demo-attenuating-delegation
```

### Why This Package

A local run can expose a permission or revocation regression without an inference server.

### When to Use

Use this project to check attenuating delegation behavior against the local SDK checkout.

### Features

Exercise grant attenuation with ephemeral keys and SQLite stores.

### Non-Goals

This example does not provision production accounts, keys or infrastructure.

---

## Getting Started

### Prerequisites

Python 3.11–3.15 and uv. No model or network service is needed.

### Installation

Use the checkout command above to resolve sibling SDK packages. For pip, provide the matching wheels with `python -m pip install --find-links PATH_TO_WHEELS .`.

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri-demo-attenuating-delegation` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri-demo-attenuating-delegation` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri-demo-attenuating-delegation` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri-demo-attenuating-delegation
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

Check the installed import before starting the full run.

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_attenuating_delegation/docs/readme/quick_start.py).

```python
from swarmauri_demo_attenuating_delegation.demo import main

print(main.__name__)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The snippet prints the name of the installed entry function.

---

## Usage

### Common Workflows

Compare the allowed read with denied writes, cross-tenant reads, excess depth and revocation.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_attenuating_delegation/docs/readme/usage.py).

```python
from swarmauri_demo_attenuating_delegation.demo import main

if __name__ == "__main__":
    raise SystemExit(main())
```
<!-- readme-standards:end example.usage -->

### Configuration

No model or network service is needed.

### Error Handling

Check the first exception and the prerequisites above. Use `uv sync` from the project folder to rebuild the environment.

### Best Practices

Use disposable data. Keep credentials out of the checkout.

---

## Package Boundary

### What It Owns

The application owns the scenario inputs and the command that starts this run.

### Public API and Import Surfaces

Use `demo-attenuating-delegation` after installation.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `console_scripts` → `demo-attenuating-delegation` → `swarmauri_demo_attenuating_delegation.demo:main`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

`swarmauri_delegation_attenuating`, `swarmauri_grantstore_sqlite`, `swarmauri_permission_default`, `swarmauri_permission_explicit`, `swarmauri_taskrecord_default`, `swarmauri_taskstore_sqlite`, `swarmauri_workflowfixtures_local`.

### Protocol Consumers

The command invokes the SDK directly. See [the application](src/swarmauri_demo_attenuating_delegation/demo.py) for the call sequence.

### Extensions

Keep provider configuration in the calling application.

---

## Operations and Readiness

### Operational Requirements

The process needs a writable temporary directory for its grant and task stores.

### Health and Observability

Expect two ALLOW lines and five DENY lines. The last line rejects access after revocation.

### Security and Resource Limits

Use synthetic inputs. Never commit local secrets, service responses or run databases.

### Compatibility

Use the matching SDK checkout when resolving local dependencies.

---

## Verification

### Tests

Run `uv run pytest -q` from this directory.

### Certification Status

This example has no independent certification.

### Evidence

The [local tests](tests/unit/) describe the checks and assertions.

---

## FAQ

### Why

Why use a checkout? It selects the matching local SDK sources.

### How

How do I run it? Use `uv run --locked demo-attenuating-delegation`.

### When

When should I rerun the tests? After changing the SDK dependencies or the example inputs.

---

## Documentation and Related Packages

### More Documentation

See the [demos catalog](../../90-demos/README.md).

### Related Packages

See [project dependencies](pyproject.toml).

### Project Links

<!-- readme-standards:begin project-links -->
- [pypi: swarmauri-demo-attenuating-delegation](https://pypi.org/project/swarmauri-demo-attenuating-delegation/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Pair changes to the example with a behavioral test.

### Development Setup

Use `uv sync` in this directory.

### Notes for Maintainers

Keep generated credentials out of fixtures and logs.

---

## Governance

### Ownership and Decision Making

SDK maintainers review changes to this example.

### Standards and Policies

Follow the [package README policy](../../../tools/readme/POLICY.md).

### Lifecycle and Migration

This project is maintained in the SDK repository.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_attenuating_delegation/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_attenuating_delegation/NOTICE) for attribution.
<!-- readme-standards:end notices -->
