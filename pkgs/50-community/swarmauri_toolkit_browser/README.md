# swarmauri_toolkit_browser

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_toolkit_browser</strong></p>
<p align="center">Expose browser navigation, observation and interaction as agent tools.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_toolkit_browser/"><img alt="pypi: swarmauri_toolkit_browser unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_toolkit_browser%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_browser/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_browser/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_browser/pyproject.toml"><img alt="Layer: community" src="https://img.shields.io/static/v1?label=Layer&amp;message=community&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_browser/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_browser/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_browser/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_toolkit_browser/"><img alt="pypi downloads: swarmauri_toolkit_browser: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_toolkit_browser%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_browser/README.md"><img alt="README hits: swarmauri_toolkit_browser" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/50-community/swarmauri_toolkit_browser/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_browser/tests/unit/test_toolkit_browser.py"><img alt="Tests: package tests" src="https://img.shields.io/static/v1?label=Tests&amp;message=package%20tests&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_browser/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_browser/tests/unit/test_toolkit_browser.py"><img alt="Evidence: source and tests" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20tests&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Expose browser navigation, observation and interaction as agent tools.

### Why This Package

Use BrowserToolkit to integrate browser with the SDK through its toolkits namespace.

### When to Use

Expose browser navigation, observation and interaction as agent tools in a Python application.

### Features

- Expose browser navigation, observation and interaction as agent tools.
- Load BrowserToolkit through the swarmauri.toolkits entry point.

### Non-Goals

The caller supplies credentials and determines which operations are authorized.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15 and install the package in the environment running the agent.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_toolkit_browser` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_toolkit_browser` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_toolkit_browser` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_toolkit_browser
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_browser/docs/readme/quick_start.py).

```python
from swarmauri_toolkit_browser import BrowserToolkit

print(BrowserToolkit.__name__)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints BrowserToolkit without opening a network connection.

---

## Usage

### Common Workflows

Inspect the registered component type before configuring BrowserToolkit.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_browser/docs/readme/usage.py).

```python
from swarmauri_toolkit_browser import BrowserToolkit


async def inspect(page):
    toolkit = BrowserToolkit(page=page, actions=["snapshot"])
    return await toolkit.tools["browser_snapshot"].acall()
```
<!-- readme-standards:end example.usage -->

### Configuration

Import BrowserToolkit from swarmauri_toolkit_browser. See the package tests for a complete invocation.

### Error Handling

Handle validation errors before retrying. Check the outcome of writes before repeating them.

### Best Practices

Keep live connections local to the task and limit access to trusted endpoints.

---

## Package Boundary

### What It Owns

Expose browser navigation, observation and interaction as agent tools.

### Public API and Import Surfaces

Import `BrowserToolkit` directly from `swarmauri_toolkit_browser`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.toolkits` → `BrowserToolkit` → `swarmauri_toolkit_browser:BrowserToolkit`
- `swarmauri.tools` → `BrowserBackTool` → `swarmauri_toolkit_browser:BrowserBackTool`
- `swarmauri.tools` → `BrowserCheckTool` → `swarmauri_toolkit_browser:BrowserCheckTool`
- `swarmauri.tools` → `BrowserClickTool` → `swarmauri_toolkit_browser:BrowserClickTool`
- `swarmauri.tools` → `BrowserCloseTabTool` → `swarmauri_toolkit_browser:BrowserCloseTabTool`
- `swarmauri.tools` → `BrowserDownloadTool` → `swarmauri_toolkit_browser:BrowserDownloadTool`
- `swarmauri.tools` → `BrowserDragTool` → `swarmauri_toolkit_browser:BrowserDragTool`
- `swarmauri.tools` → `BrowserFillTool` → `swarmauri_toolkit_browser:BrowserFillTool`
- `swarmauri.tools` → `BrowserForwardTool` → `swarmauri_toolkit_browser:BrowserForwardTool`
- `swarmauri.tools` → `BrowserGetTextTool` → `swarmauri_toolkit_browser:BrowserGetTextTool`
- `swarmauri.tools` → `BrowserGetTitleTool` → `swarmauri_toolkit_browser:BrowserGetTitleTool`
- `swarmauri.tools` → `BrowserHandleDialogTool` → `swarmauri_toolkit_browser:BrowserHandleDialogTool`
- `swarmauri.tools` → `BrowserHoverTool` → `swarmauri_toolkit_browser:BrowserHoverTool`
- `swarmauri.tools` → `BrowserListTabsTool` → `swarmauri_toolkit_browser:BrowserListTabsTool`
- `swarmauri.tools` → `BrowserNavigateTool` → `swarmauri_toolkit_browser:BrowserNavigateTool`
- `swarmauri.tools` → `BrowserOpenTabTool` → `swarmauri_toolkit_browser:BrowserOpenTabTool`
- `swarmauri.tools` → `BrowserPressTool` → `swarmauri_toolkit_browser:BrowserPressTool`
- `swarmauri.tools` → `BrowserReloadTool` → `swarmauri_toolkit_browser:BrowserReloadTool`
- `swarmauri.tools` → `BrowserScreenshotTool` → `swarmauri_toolkit_browser:BrowserScreenshotTool`
- `swarmauri.tools` → `BrowserScrollTool` → `swarmauri_toolkit_browser:BrowserScrollTool`
- `swarmauri.tools` → `BrowserSelectTool` → `swarmauri_toolkit_browser:BrowserSelectTool`
- `swarmauri.tools` → `BrowserSnapshotTool` → `swarmauri_toolkit_browser:BrowserSnapshotTool`
- `swarmauri.tools` → `BrowserSwitchTabTool` → `swarmauri_toolkit_browser:BrowserSwitchTabTool`
- `swarmauri.tools` → `BrowserTypeTool` → `swarmauri_toolkit_browser:BrowserTypeTool`
- `swarmauri.tools` → `BrowserUploadTool` → `swarmauri_toolkit_browser:BrowserUploadTool`
- `swarmauri.tools` → `BrowserWaitForTool` → `swarmauri_toolkit_browser:BrowserWaitForTool`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

Supply runtime dependencies in application code.

### Protocol Consumers

SDK applications can use the swarmauri.toolkits interface.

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

Run `uv run --package swarmauri_toolkit_browser pytest tests/unit/test_toolkit_browser.py` from this package.

### Certification Status

No independent certification is claimed.

### Evidence

See tests/unit/test_toolkit_browser.py for executable checks.

---

## FAQ

### Why

Expose browser navigation, observation and interaction as agent tools.

### How

Instantiate BrowserToolkit directly in the consuming application.

### When

Use this integration when your workflow needs toolkit browser support.

---

## Documentation and Related Packages

### More Documentation

See [BrowserToolkit](./swarmauri_toolkit_browser/BrowserToolkit.py) for supported methods and configuration.

### Related Packages

`swarmauri_base` supplies the component bases. `swarmauri_core` defines the interfaces.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_toolkit_browser](https://pypi.org/project/swarmauri_toolkit_browser/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Submit changes through the [Swarmauri contribution guide](../../../AGENTS.md).

### Development Setup

From the repository root, run `uv run --directory pkgs --package swarmauri_toolkit_browser pytest 50-community/swarmauri_toolkit_browser/tests`.

### Notes for Maintainers

Run the BrowserToolkit tests before modifying the public API.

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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_browser/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_browser/NOTICE) for attribution.
<!-- readme-standards:end notices -->
