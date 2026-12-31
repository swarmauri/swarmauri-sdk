# swarmauri_tests_support

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_tests_support</strong></p>
<p align="center">Apply time limits to SDK test functions.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_tests_support/"><img alt="pypi: swarmauri_tests_support unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_tests_support%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/pyproject.toml"><img alt="Layer: tests" src="https://img.shields.io/static/v1?label=Layer&amp;message=tests&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_tests_support/"><img alt="pypi downloads: swarmauri_tests_support: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_tests_support%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/README.md"><img alt="README hits: swarmauri_tests_support" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/95-tests/swarmauri_tests_support/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Apply time limits to SDK test functions.

### Why This Package

`swarmauri_tests_support` isolates this responsibility: Apply time limits to SDK test functions. Its [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/src/swarmauri_tests_support/__init__.py) exposes `timeout`, allowing consumers to select this package without treating adjacent packages as part of its public contract.

### When to Use

Use this module to apply time limits to sdk test functions.

### Features

- Apply per-test time limits with `timeout`.
- Enable the shared wire ownership check with
  `pytest_plugins = ("swarmauri_tests_support.wire",)` in a test module.
  Pass the installed package to the `assert_specs_ownership` fixture.
- Enable shared evolution checks with `-p swarmauri_tests_support.evolution`
  in pytest addopts. Import the relevant tests from
  `swarmauri_tests_support.tests.evolution` in the participating package's
  test module and declare the providers as development dependencies.
- Use the helper without component registration.
- Support Python 3.11, 3.12, 3.13, 3.14, and 3.15.

### Non-Goals

The application owns authorization, persistence and delivery.

---

## Getting Started

### Prerequisites

Python `>=3.11,<3.16` is required. The [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/pyproject.toml) declares runtime dependencies including `swarmauri-core`, `swarmauri-base`. Read the example’s inputs and service requirements before execution.

### Installation

Install the package with its declared dependencies. Use matching `swarmauri_core` and `swarmauri_base` 0.12.x wheels from this checkout.

```sh
uv pip install ./pkgs/95-tests/swarmauri_tests_support
pip install ./pkgs/95-tests/swarmauri_tests_support
```

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_tests_support` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_tests_support` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_tests_support` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_tests_support
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/docs/readme/quick_start.py).

```python
from swarmauri_tests_support import timeout

assert callable(timeout)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example demonstrates the documented `swarmauri_tests_support` source boundary or workflow. Complete its required configuration first. README CI checks the maintained source’s syntax and declarations; it does not claim that external services or the application workflow were exercised.

---

## Usage

### Common Workflows

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/docs/readme/usage.py).

```python
from inspect import signature
from swarmauri_tests_support import timeout

assert callable(timeout)

print(signature(timeout))
```
<!-- readme-standards:end example.usage -->

The following is composition code. Injected dependency names are host configuration, not bundled mock providers. Async statements run inside an async function.


See [the complete architecture and deployment guide](../../../docs/examples/composable-execution/README.md) for concrete local commands, live OIDC integration, HTTP hosting, lifecycle semantics and failure recovery.

### Configuration

Configure `swarmauri_tests_support` through the APIs in [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/src/swarmauri_tests_support/__init__.py); its [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/pyproject.toml) describes installation requirements, not an implicit service configuration. No additional package-global configuration contract is inferred from dependencies.

### Error Handling

Handle invalid fields at construction and validate inputs before storing or forwarding them.

### Best Practices

Use the explicit `swarmauri_tests_support` imports documented below and keep collaborator configuration with the caller. Run the package’s relevant tests after changing `timeout`; an import or successful installation alone does not establish its runtime guarantees.

---

## Package Boundary

### What It Owns

`swarmauri_tests_support` is a shared pytest plugin in `95-tests`. Apply time limits to SDK test functions.

### Public API and Import Surfaces

Import namespace: `swarmauri_tests_support`.

Source-declared exports or types: `timeout`.

Inspect [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/src/swarmauri_tests_support/__init__.py) for exact signatures; this inventory does not designate every internal module as stable.

### Entry Points

<!-- readme-standards:begin entry-points -->
This package declares no command-line, GUI, or plugin entry points in its manifest.
<!-- readme-standards:end entry-points -->

### Injected Dependencies

Direct dependencies include `swarmauri-core`, `swarmauri-base`.

### Protocol Consumers

Use this variant with conversation compaction.

### Extensions

For `swarmauri_tests_support`, use the source-declared public interfaces (`timeout`) when composing or extending behavior. Its entry-point section below is authoritative for registered plugins; no additional extension loader is inferred from the package name.

---

## Operations and Readiness

### Operational Requirements

Operate `swarmauri_tests_support` according to its actual entry points and collaborators. The dependency and Python requirements in the [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/pyproject.toml) are prerequisites; deployment topology, credentials, and readiness remain the responsibility of the consuming application unless explicitly documented above.

### Health and Observability

This README does not establish a standalone health endpoint for `swarmauri_tests_support`. Observe the concrete caller’s results, exceptions, and existing test reports. An application that embeds this package must define its own health and telemetry contract.

### Security and Resource Limits

Apply the input, credential, and resource constraints implemented in [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/src/swarmauri_tests_support/__init__.py). The `swarmauri_tests_support` README gate is a documentation check, not a security review or a substitute for the implementation’s limits and caller authorization.

### Compatibility

This source version of `swarmauri_tests_support` declares Python `>=3.11,<3.16`. Consult its dependency constraints before upgrading. Source-version and registry-version badges have separate meanings; this migration makes no additional platform or interoperability certification claim.

---

## Verification

### Tests

From `pkgs/`, with the workspace dependencies installed:

```sh
uv run --package swarmauri_tests_support --directory standards/swarmauri_tests_support pytest
uv run --package swarmauri_tests_support --directory standards/swarmauri_tests_support ruff check .
```

Tests cover class discovery, the family base and both examples.

### Certification Status

No external certification is asserted for `swarmauri_tests_support` by this documentation migration. README conformance, example syntax, runtime tests, and protocol or security certification are distinct evidence scopes.

### Evidence

The [README standards CI](https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml) records mechanical documentation results for its tested commit. The [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/src/swarmauri_tests_support/__init__.py) and example sources support the package-boundary description; external runtime behavior requires its own test evidence.

---

## FAQ

### Why

**Why select this package?** Use `timeout` to apply time limits to SDK test functions.

### How

**How do I start?** Install or synchronize the environment under Getting Started, follow the maintained example for `swarmauri_tests_support`, and consult [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/src/swarmauri_tests_support/__init__.py) for the exact types and signatures involved.

### When

**When should I validate an upgrade?** Recheck `swarmauri_tests_support` whenever its source version, declared collaborators, configuration, or caller changes. Run relevant behavioral tests in addition to the README gate before promotion.

---

## Documentation and Related Packages

### More Documentation

The [repository contribution guide](https://github.com/swarmauri/swarmauri-sdk/blob/master/CONTRIBUTING.md), [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/src/swarmauri_tests_support/__init__.py), and [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/pyproject.toml) provide the supporting context for `swarmauri_tests_support`. The [README policy](https://github.com/groupsum/readme-standards/blob/master/docs/outline.md) defines the common document structure.

### Related Packages

- [swarmauri_base](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/20-bases/swarmauri_base/README.md): Reusable Swarmauri base classes, mixins, and dynamic Pydantic component models for composable intelligence infrastructure.
- [swarmauri_core](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/10-interfaces/swarmauri_core/README.md): Core interface contracts and shared types for Swarmauri composable intelligence infrastructure components.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_tests_support](https://pypi.org/project/swarmauri_tests_support/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Follow the repository [contribution guide](https://github.com/swarmauri/swarmauri-sdk/blob/master/AGENTS.md).

### Development Setup

Work from the `pkgs/95-tests/swarmauri_tests_support` checkout. Synchronize its declared development environment with uv, then run the relevant package tests and `python -m pytest tests/unit/test_readme_sources.py`. The repository’s dedicated README job installs `readme-standards==0.1.6` without resolving unrelated runtime packages.

### Notes for Maintainers

Edit authored prose directly in this `swarmauri_tests_support` README. Update source examples in `docs/readme/`, then run `readme-standards render --root . --write` from the package directory and review the diff. Required headings and generated blocks come from package-guide-v1.

---

## Governance

### Ownership and Decision Making

Changes to `swarmauri_tests_support` follow the maintainer review process of [swarmauri/swarmauri-sdk](https://github.com/swarmauri/swarmauri-sdk) and its contribution guide. Author attribution remains in the [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/pyproject.toml); this README does not assign new publishing or administrative authority.

### Standards and Policies

`swarmauri_tests_support` follows the versioned [package-guide-v1 outline](https://github.com/groupsum/readme-standards/blob/master/docs/outline.md). All fixed headings, hierarchy, order, separators, and package-specific branding are checked by CI; reviewers assess the accuracy and usefulness of authored claims.

### Lifecycle and Migration

The `swarmauri_tests_support` source version is `0.1.0`. This change standardizes documentation and adds a development-only gate; it does not publish a new runtime version or declare a previously unpublished package released. Preserve explicit deprecation and replacement instructions where present.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/95-tests/swarmauri_tests_support/NOTICE) for attribution.
<!-- readme-standards:end notices -->
