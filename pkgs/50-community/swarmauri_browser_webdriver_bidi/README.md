# swarmauri_browser_webdriver_bidi

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_browser_webdriver_bidi</strong></p>
<p align="center">Operate browsing contexts through WebDriver BiDi.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_browser_webdriver_bidi/"><img alt="pypi: swarmauri_browser_webdriver_bidi unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_browser_webdriver_bidi%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_webdriver_bidi/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_webdriver_bidi/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_webdriver_bidi/pyproject.toml"><img alt="Layer: community" src="https://img.shields.io/static/v1?label=Layer&amp;message=community&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_webdriver_bidi/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_webdriver_bidi/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_webdriver_bidi/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_browser_webdriver_bidi/"><img alt="pypi downloads: swarmauri_browser_webdriver_bidi: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_browser_webdriver_bidi%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_webdriver_bidi/README.md"><img alt="README hits: swarmauri_browser_webdriver_bidi" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/50-community/swarmauri_browser_webdriver_bidi/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_webdriver_bidi/tests/unit/test_browser_webdriver_bidi.py"><img alt="Tests: package tests" src="https://img.shields.io/static/v1?label=Tests&amp;message=package%20tests&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_webdriver_bidi/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_webdriver_bidi/tests/unit/test_browser_webdriver_bidi.py"><img alt="Evidence: source and tests" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20tests&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Operate browsing contexts through WebDriver BiDi.

### Why This Package

Use WebDriverBiDiBrowser to integrate bidi with the SDK through its browsers namespace.

### When to Use

Operate browsing contexts through WebDriver BiDi in a Python application.

### Features

- Operate browsing contexts through WebDriver BiDi.
- Load WebDriverBiDiBrowser through the swarmauri.browsers entry point.

### Non-Goals

The caller supplies credentials and determines which operations are authorized.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15 and install the package in the environment running the agent.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_browser_webdriver_bidi` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_browser_webdriver_bidi` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_browser_webdriver_bidi` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_browser_webdriver_bidi
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_webdriver_bidi/docs/readme/quick_start.py).

```python
from swarmauri_browser_webdriver_bidi import WebDriverBiDiBrowser

print(WebDriverBiDiBrowser.__name__)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints WebDriverBiDiBrowser without opening a network connection.

---

## Usage

### Common Workflows

Inspect the registered component type before configuring WebDriverBiDiBrowser.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_webdriver_bidi/docs/readme/usage.py).

```python
from swarmauri_browser_webdriver_bidi import WebDriverBiDiBrowser


async def title(client, url):
    async with WebDriverBiDiBrowser(client=client) as browser:
        page = await browser.open(url)
        return await page.perform("get_title")
```
<!-- readme-standards:end example.usage -->

### Configuration

Import WebDriverBiDiBrowser from swarmauri_browser_webdriver_bidi. See the package tests for a complete invocation.

### Error Handling

Handle validation errors before retrying. Check the outcome of writes before repeating them.

### Best Practices

Keep live connections local to the task and limit access to trusted endpoints.

---

## Package Boundary

### What It Owns

Operate browsing contexts through WebDriver BiDi.

### Public API and Import Surfaces

Import `WebDriverBiDiBrowser` directly from `swarmauri_browser_webdriver_bidi`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.browsers` → `WebDriverBiDiBrowser` → `swarmauri_browser_webdriver_bidi:WebDriverBiDiBrowser`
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

Run `uv run --package swarmauri_browser_webdriver_bidi pytest tests/unit/test_browser_webdriver_bidi.py` from this package.

### Certification Status

No independent certification is claimed.

### Evidence

See tests/unit/test_browser_webdriver_bidi.py for executable checks.

---

## FAQ

### Why

Operate browsing contexts through WebDriver BiDi.

### How

Instantiate WebDriverBiDiBrowser directly in the consuming application.

### When

Use this integration when your workflow needs browser webdriver bidi support.

---

## Documentation and Related Packages

### More Documentation

See [WebDriverBiDiBrowser](./swarmauri_browser_webdriver_bidi/WebDriverBiDiBrowser.py) for supported methods and configuration.

### Related Packages

`swarmauri_base` supplies the component bases. `swarmauri_core` defines the interfaces.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_browser_webdriver_bidi](https://pypi.org/project/swarmauri_browser_webdriver_bidi/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Submit changes through the [Swarmauri contribution guide](../../../AGENTS.md).

### Development Setup

From the repository root, run `uv run --directory pkgs --package swarmauri_browser_webdriver_bidi pytest 50-community/swarmauri_browser_webdriver_bidi/tests`.

### Notes for Maintainers

Run the WebDriverBiDiBrowser tests before modifying the public API.

---

## Governance

### Ownership and Decision Making

The Swarmauri SDK maintainers review changes to this community integration.

### Standards and Policies

This README follows the repository's [package README policy](../../../tools/readme/POLICY.md).

### Lifecycle and Migration

This initial community package is available from a repository checkout. Reconnect to rebuild callable tools from server metadata.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_webdriver_bidi/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_browser_webdriver_bidi/NOTICE) for attribution.
<!-- readme-standards:end notices -->
