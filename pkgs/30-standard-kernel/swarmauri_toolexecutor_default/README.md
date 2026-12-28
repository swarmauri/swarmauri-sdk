# swarmauri_toolexecutor_default

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_toolexecutor_default</strong></p>
<p align="center">A tool executor with synchronous and asynchronous dispatch and execution policy checks.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_toolexecutor_default/"><img alt="pypi: swarmauri_toolexecutor_default unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_toolexecutor_default%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/pyproject.toml"><img alt="Layer: swarmauri_standard" src="https://img.shields.io/static/v1?label=Layer&amp;message=swarmauri_standard&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_toolexecutor_default/"><img alt="pypi downloads: swarmauri_toolexecutor_default: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_toolexecutor_default%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/README.md"><img alt="README hits: swarmauri_toolexecutor_default" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

A tool executor with synchronous and asynchronous dispatch and execution policy checks.

### Why This Package

`swarmauri_toolexecutor_default` isolates this responsibility: A tool executor with synchronous and asynchronous dispatch and execution policy checks. Its [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/swarmauri_toolexecutor_default/__init__.py) exposes `ToolExecutor`, allowing consumers to select this package without treating adjacent packages as part of its public contract.

### When to Use

Use `ToolExecutor` wherever a caller accepts `ToolExecutorBase`. Import it from `swarmauri_toolexecutor_default` to use it independently of the legacy bundle.

### Features

- Export `ToolExecutor` with SDK interface/base-class inheritance and entry-point discovery.
- Validate ToolExecutor data through the existing `ToolExecutorBase` contract.
- Round-trip configuration through JSON with the usage example.
- Support Python 3.11, 3.12, 3.13, 3.14, and 3.15.

### Non-Goals

The application owns authorization, persistence and delivery.

---

## Getting Started

### Prerequisites

Python `>=3.11,<3.16` is required. The [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/pyproject.toml) declares runtime dependencies including `swarmauri-core`, `swarmauri-base`. Read the example’s inputs and service requirements before execution.

### Installation

Install the package with its declared dependencies. Use matching `swarmauri_core` and `swarmauri_base` 0.12.x wheels from this checkout.

```sh
uv pip install ./pkgs/30-standard-kernel/swarmauri_toolexecutor_default
pip install ./pkgs/30-standard-kernel/swarmauri_toolexecutor_default
```

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_toolexecutor_default` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_toolexecutor_default` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_toolexecutor_default` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_toolexecutor_default
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/docs/readme/quick_start.py).

```python
from swarmauri_toolexecutor_default import ToolExecutor

item = ToolExecutor()
assert callable(item.execute) and callable(item.aexecute)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example demonstrates the documented `swarmauri_toolexecutor_default` source boundary or workflow. Complete its required configuration first. README CI checks the maintained source’s syntax and declarations; it does not claim that external services or the application workflow were exercised.

---

## Usage

### Common Workflows

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/docs/readme/usage.py).

```python
from swarmauri_toolexecutor_default import ToolExecutor

item = ToolExecutor()
assert callable(item.execute) and callable(item.aexecute)
payload = item.model_dump_json()
restored = ToolExecutor.model_validate_json(payload)
assert restored.model_dump() == item.model_dump()
```
<!-- readme-standards:end example.usage -->

The following is composition code. Injected dependency names are host configuration, not bundled mock providers. Async statements run inside an async function.


See [the complete architecture and deployment guide](../../../docs/examples/composable-execution/README.md) for concrete local commands, live OIDC integration, HTTP hosting, lifecycle semantics and failure recovery.

### Configuration

Configure `swarmauri_toolexecutor_default` through the APIs in [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/swarmauri_toolexecutor_default/__init__.py); its [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/pyproject.toml) describes installation requirements, not an implicit service configuration. No additional package-global configuration contract is inferred from dependencies.

### Error Handling

Handle invalid fields at construction and validate inputs before storing or forwarding them.

### Best Practices

Use the explicit `swarmauri_toolexecutor_default` imports documented below and keep collaborator configuration with the caller. Run the package’s relevant tests after changing `ToolExecutor`; an import or successful installation alone does not establish its runtime guarantees.

---

## Package Boundary

### What It Owns

`swarmauri_toolexecutor_default` is located in `standards` and owns a tool executor with synchronous and asynchronous dispatch and execution policy checks. Source-declared APIs include `ToolExecutor`. The [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/pyproject.toml) records its direct dependency boundary.

### Public API and Import Surfaces

Import namespace: `swarmauri_toolexecutor_default`.

Source-declared exports or types: `ToolExecutor`.

Inspect [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/swarmauri_toolexecutor_default/__init__.py) for exact signatures; this inventory does not designate every internal module as stable.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.tool_executors` → `ToolExecutor` → `swarmauri_toolexecutor_default:ToolExecutor`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

Direct dependencies include `swarmauri-core`, `swarmauri-base`.

### Protocol Consumers

Direct SDK consumers include `swarmauri_agent_runner`, `swarmauri_invoker_tool`.

### Extensions

For `swarmauri_toolexecutor_default`, use the source-declared public interfaces (`ToolExecutor`) when composing or extending behavior. Its entry-point section below is authoritative for registered plugins; no additional extension loader is inferred from the package name.

---

## Operations and Readiness

### Operational Requirements

Operate `swarmauri_toolexecutor_default` according to its actual entry points and collaborators. The dependency and Python requirements in the [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/pyproject.toml) are prerequisites; deployment topology, credentials, and readiness remain the responsibility of the consuming application unless explicitly documented above.

### Health and Observability

This README does not establish a standalone health endpoint for `swarmauri_toolexecutor_default`. Observe the concrete caller’s results, exceptions, and existing test reports. An application that embeds this package must define its own health and telemetry contract.

### Security and Resource Limits

Apply the input, credential, and resource constraints implemented in [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/swarmauri_toolexecutor_default/__init__.py). The `swarmauri_toolexecutor_default` README gate is a documentation check, not a security review or a substitute for the implementation’s limits and caller authorization.

### Compatibility

This source version of `swarmauri_toolexecutor_default` declares Python `>=3.11,<3.16`. Consult its dependency constraints before upgrading. Source-version and registry-version badges have separate meanings; this migration makes no additional platform or interoperability certification claim.

---

## Verification

### Tests

From `pkgs/`, with the workspace dependencies installed:

```sh
uv run --package swarmauri_toolexecutor_default --directory standards/swarmauri_toolexecutor_default pytest
uv run --package swarmauri_toolexecutor_default --directory standards/swarmauri_toolexecutor_default ruff check .
```

Tests cover class discovery, the family base and both examples.

### Certification Status

No external certification is asserted for `swarmauri_toolexecutor_default` by this documentation migration. README conformance, example syntax, runtime tests, and protocol or security certification are distinct evidence scopes.

### Evidence

The [README standards CI](https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml) records mechanical documentation results for its tested commit. The [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/swarmauri_toolexecutor_default/__init__.py) and example sources support the package-boundary description; external runtime behavior requires its own test evidence.

---

## FAQ

### Why

**Why select this package?** `swarmauri_toolexecutor_default` provides a tool executor with synchronous and asynchronous dispatch and execution policy checks; use its own API boundary rather than assuming neighboring packages are bundled or configured automatically.

### How

**How do I start?** Install or synchronize the environment under Getting Started, follow the maintained example for `swarmauri_toolexecutor_default`, and consult [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/swarmauri_toolexecutor_default/__init__.py) for the exact types and signatures involved.

### When

**When should I validate an upgrade?** Recheck `swarmauri_toolexecutor_default` whenever its source version, declared collaborators, configuration, or caller changes. Run relevant behavioral tests in addition to the README gate before promotion.

---

## Documentation and Related Packages

### More Documentation

The [repository contribution guide](https://github.com/swarmauri/swarmauri-sdk/blob/master/CONTRIBUTING.md), [package source](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/swarmauri_toolexecutor_default/__init__.py), and [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/pyproject.toml) provide the supporting context for `swarmauri_toolexecutor_default`. The [README policy](https://github.com/groupsum/readme-standards/blob/master/docs/outline.md) defines the common document structure.

### Related Packages

- [swarmauri_base](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/20-bases/swarmauri_base/README.md): Reusable Swarmauri base classes, mixins, and dynamic Pydantic component models for composable intelligence infrastructure.
- [swarmauri_core](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/10-interfaces/swarmauri_core/README.md): Core interface contracts and shared types for Swarmauri composable intelligence infrastructure components.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_toolexecutor_default](https://pypi.org/project/swarmauri_toolexecutor_default/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Follow the repository [contribution guide](https://github.com/swarmauri/swarmauri-sdk/blob/master/AGENTS.md).

### Development Setup

Work from the `pkgs/30-standard-kernel/swarmauri_toolexecutor_default` checkout. Synchronize its declared development environment with uv, then run the relevant package tests and `python -m pytest tests/unit/test_readme_sources.py`. The repository’s dedicated README job installs `readme-standards==0.1.6` without resolving unrelated runtime packages.

### Notes for Maintainers

Edit authored prose directly in this `swarmauri_toolexecutor_default` README. Update source examples in `docs/readme/`, then run `readme-standards render --root . --write` from the package directory and review the diff. Required headings and generated blocks come from package-guide-v1.

---

## Governance

### Ownership and Decision Making

Changes to `swarmauri_toolexecutor_default` follow the maintainer review process of [swarmauri/swarmauri-sdk](https://github.com/swarmauri/swarmauri-sdk) and its contribution guide. Author attribution remains in the [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/pyproject.toml); this README does not assign new publishing or administrative authority.

### Standards and Policies

`swarmauri_toolexecutor_default` follows the versioned [package-guide-v1 outline](https://github.com/groupsum/readme-standards/blob/master/docs/outline.md). All fixed headings, hierarchy, order, separators, and package-specific branding are checked by CI; reviewers assess the accuracy and usefulness of authored claims.

### Lifecycle and Migration

The `swarmauri_toolexecutor_default` source version is `0.1.0`. This change standardizes documentation and adds a development-only gate; it does not publish a new runtime version or declare a previously unpublished package released. Preserve explicit deprecation and replacement instructions where present.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_toolexecutor_default/NOTICE) for attribution.
<!-- readme-standards:end notices -->
