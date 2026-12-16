# swarmauri_browser_extension

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_browser_extension</strong></p>
<p align="center">Control an authorized tab through an extension messaging bridge.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_browser_extension/"><img alt="pypi: swarmauri_browser_extension unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_browser_extension%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_extension/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_extension/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_extension/pyproject.toml"><img alt="Layer: community" src="https://img.shields.io/static/v1?label=Layer&amp;message=community&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_extension/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_extension/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_extension/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_browser_extension/"><img alt="pypi downloads: swarmauri_browser_extension: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_browser_extension%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_extension/README.md"><img alt="README hits: swarmauri_browser_extension" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/50-community/swarmauri_browser_extension/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_extension/tests/unit/test_browser_extension.py"><img alt="Tests: package tests" src="https://img.shields.io/static/v1?label=Tests&amp;message=package%20tests&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_extension/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_extension/tests/unit/test_browser_extension.py"><img alt="Evidence: source and tests" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20tests&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Control an authorized tab through an extension messaging bridge.

### Why This Package

Use ExtensionBrowser to integrate extension with the SDK through its browsers namespace.

### When to Use

Control an authorized tab through an extension messaging bridge in a Python application.

### Features

- Control an authorized tab through an extension messaging bridge.
- Load ExtensionBrowser through the swarmauri.browsers entry point.

### Non-Goals

The caller supplies credentials and determines which operations are authorized.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15 and install the package in the environment running the agent.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_browser_extension` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_browser_extension` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_browser_extension` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_browser_extension
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_extension/docs/readme/quick_start.py).

```python
from swarmauri_browser_extension import ExtensionBrowser

print(ExtensionBrowser.__name__)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints ExtensionBrowser without opening a network connection.

---

## Usage

### Common Workflows

Control an authorized tab through an extension messaging bridge.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_extension/docs/readme/usage.py).

```python
from swarmauri_browser_extension import ExtensionBrowser


async def title(request, tab_id):
    async with ExtensionBrowser(request=request) as browser:
        context = await browser.new_context(tab_id=tab_id)
        page = await context.new_page()
        return await page.perform("get_title")
```
<!-- readme-standards:end example.usage -->

### Configuration

Load the packaged `bridge.js` in an isolated extension world and bind
`createHandler(selectedTabId)` to an authorized tab. Supply an asynchronous
`request(message)` function that sends the message to that handler over
your authenticated extension channel and returns the reply. The host owns
the channel and tab consent. The handler limits navigation to the same origin.
Closing the Python context detaches it and leaves the user tab open.

Import ExtensionBrowser from swarmauri_browser_extension. See the package tests for a complete invocation.

### Error Handling

Handle validation errors before retrying. Check the outcome of writes before repeating them.

### Best Practices

Keep live connections local to the task and limit access to trusted endpoints.

---

## Package Boundary

### What It Owns

Control an authorized tab through an extension messaging bridge.

### Public API and Import Surfaces

Import `ExtensionBrowser` directly from `swarmauri_browser_extension`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.browsers` → `ExtensionBrowser` → `swarmauri_browser_extension:ExtensionBrowser`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

Supply runtime dependencies in application code.

### Protocol Consumers

SDK applications can use the swarmauri.browsers interface.

### Extensions

Implement the same interface for alternative providers.

---

## Operations and Readiness

### Operational Requirements

Run in an isolated application environment with explicit permissions.

### Health and Observability

Track operation duration and errors without logging sensitive payloads.

### Security and Resource Limits

Keep credentials out of logs and limit concurrent operations.

### Compatibility

Supports Python 3.11 through 3.15.

---

## Verification

### Tests

Run `uv run --package swarmauri_browser_extension pytest tests/unit/test_browser_extension.py` from this package.

### Certification Status

No independent certification is claimed.

### Evidence

See tests/unit/test_browser_extension.py for executable checks.

---

## FAQ

### Why

Control an authorized tab through an extension messaging bridge.

### How

Instantiate ExtensionBrowser directly in the consuming application.

### When

Use this integration when your workflow needs browser extension support.

---

## Documentation and Related Packages

### More Documentation

See [ExtensionBrowser](./swarmauri_browser_extension/ExtensionBrowser.py) for supported methods and configuration.

### Related Packages

`swarmauri_base` supplies the component bases. `swarmauri_core` defines the interfaces.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_browser_extension](https://pypi.org/project/swarmauri_browser_extension/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Submit changes through the [Swarmauri contribution guide](../../../AGENTS.md).

### Development Setup

From the repository root, run `uv run --directory pkgs --package swarmauri_browser_extension pytest 50-community/swarmauri_browser_extension/tests`.

### Notes for Maintainers

Run the ExtensionBrowser tests before modifying the public API.

---

## Governance

### Ownership and Decision Making

The Swarmauri SDK maintainers review changes to this community integration.

### Standards and Policies

This README follows the repository's [package README policy](../../../tools/readme/POLICY.md).

### Lifecycle and Migration

This initial community package is available from a repository checkout.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_extension/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_extension/NOTICE) for attribution.
<!-- readme-standards:end notices -->
