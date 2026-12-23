# swarmauri_agent_simpleconversation

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_agent_simpleconversation</strong></p>
<p align="center">Run conversational workflows with SimpleConversationAgent.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_agent_simpleconversation/"><img alt="pypi: swarmauri_agent_simpleconversation unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_agent_simpleconversation%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_simpleconversation/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_simpleconversation/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_simpleconversation/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_simpleconversation/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_simpleconversation/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_simpleconversation/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_agent_simpleconversation/"><img alt="pypi downloads: swarmauri_agent_simpleconversation: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_agent_simpleconversation%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_simpleconversation/README.md"><img alt="README hits: swarmauri_agent_simpleconversation" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_agent_simpleconversation/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_simpleconversation/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_simpleconversation/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Run conversational workflows with SimpleConversationAgent.

### Why This Package

Install swarmauri_agent_simpleconversation independently of the full SDK facade.

### When to Use

Choose this distribution when migrating code that imports SimpleConversationAgent from Standard.

### Features

- SimpleConversationAgent

### Non-Goals

The package does not install unrelated providers.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. The local examples require no network credentials.

### Installation

Install the package with your preferred Python packaging tool:
```bash
uv pip install .
```

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_agent_simpleconversation` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_agent_simpleconversation` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_agent_simpleconversation` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_agent_simpleconversation
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_simpleconversation/docs/readme/quick_start.py).

```python
from swarmauri_agent_simpleconversation import SimpleConversationAgent

print(SimpleConversationAgent.__name__)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints SimpleConversationAgent without invoking an external service.

---

## Usage

### Common Workflows

Check that plugin discovery loads the same SimpleConversationAgent object as a direct import.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_simpleconversation/docs/readme/usage.py).

```python
from importlib.metadata import distribution

from swarmauri_agent_simpleconversation import SimpleConversationAgent

entries = distribution("swarmauri_agent_simpleconversation").entry_points
entry = next(
    item for item in entries if item.name == "SimpleConversationAgent"
)
assert entry.load() is SimpleConversationAgent
```
<!-- readme-standards:end example.usage -->

### Configuration

The examples use installed package metadata and require no credentials.

### Error Handling

If discovery fails, check that swarmauri_agent_simpleconversation is installed in the active interpreter.

### Best Practices

Pin the component in the consuming project and test upgrades in isolation.

---

## Package Boundary

### What It Owns

Run conversational workflows with SimpleConversationAgent.

### Public API and Import Surfaces

Use `from swarmauri_agent_simpleconversation import SimpleConversationAgent`.

### Entry Points

Look up SimpleConversationAgent in `swarmauri.agents`.

<!-- readme-standards:begin entry-points -->
- `swarmauri.agents` → `SimpleConversationAgent` → `swarmauri_agent_simpleconversation.SimpleConversationAgent:SimpleConversationAgent`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

Supply application configuration at the call site.

### Protocol Consumers

SDK consumers can load SimpleConversationAgent by name or import it directly.

### Extensions

Use composition to add application-specific validation.

---

## Operations and Readiness

### Operational Requirements

The discovery example runs offline after installation.

### Health and Observability

Verify entry point resolution at startup.

### Security and Resource Limits

Keep credentials and sensitive inputs out of trace output.

### Compatibility

Python 3.11 through 3.15 are supported.

---

## Verification

### Tests

Run `uv run --package swarmauri_agent_simpleconversation pytest` from the package directory.

### Certification Status

No independent certification is claimed.

### Evidence

The tests execute both examples and verify plugin identity.

---

## FAQ

### Why

Installing swarmauri_agent_simpleconversation makes ownership of SimpleConversationAgent explicit.

### How

Run both examples from the active environment.

### When

Migrate before upgrading Standard.

---

## Documentation and Related Packages

### More Documentation

See the runnable examples in `docs/readme/`.

### Related Packages

See the [component migration guide](../../../docs/migrations/standard-components.md).

### Project Links

<!-- readme-standards:begin project-links -->
- [pypi: swarmauri_agent_simpleconversation](https://pypi.org/project/swarmauri_agent_simpleconversation/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

If you want to contribute to swarmauri-sdk, read up on our [guidelines for contributing](https://github.com/swarmauri/swarmauri-sdk/blob/master/contributing.md) that will help you get started.

### Development Setup

Install uv and run the unit tests from this package directory.

### Notes for Maintainers

Edit authored prose directly in this `swarmauri_agent_simpleconversation` README. Update source examples in `docs/readme/`, then run `readme-standards render --root . --write` from the package directory and review the diff. Required headings and generated blocks come from package-guide-v1.

---

## Governance

### Ownership and Decision Making

Changes to `swarmauri_agent_simpleconversation` follow the maintainer review process of [swarmauri/swarmauri-sdk](https://github.com/swarmauri/swarmauri-sdk) and its contribution guide. Author attribution remains in the [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_simpleconversation/pyproject.toml); this README does not assign new publishing or administrative authority.

### Standards and Policies

`swarmauri_agent_simpleconversation` follows the versioned [package-guide-v1 outline](https://github.com/groupsum/readme-standards/blob/master/docs/outline.md). All fixed headings, hierarchy, order, separators, and package-specific branding are checked by CI; reviewers assess the accuracy and usefulness of authored claims.

### Lifecycle and Migration

Replace imports from `swarmauri_standard.agents` with `swarmauri_agent_simpleconversation`.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_simpleconversation/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_simpleconversation/NOTICE) for attribution.
<!-- readme-standards:end notices -->
