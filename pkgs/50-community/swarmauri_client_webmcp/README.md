# swarmauri_client_webmcp

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_client_webmcp</strong></p>
<p align="center">Discover document tools and invoke retained WebMCP handles.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_client_webmcp/"><img alt="pypi: swarmauri_client_webmcp unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_client_webmcp%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_client_webmcp/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_client_webmcp/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_client_webmcp/pyproject.toml"><img alt="Layer: community" src="https://img.shields.io/static/v1?label=Layer&amp;message=community&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_client_webmcp/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_client_webmcp/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_client_webmcp/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_client_webmcp/"><img alt="pypi downloads: swarmauri_client_webmcp: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_client_webmcp%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_client_webmcp/README.md"><img alt="README hits: swarmauri_client_webmcp" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/50-community/swarmauri_client_webmcp/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_client_webmcp/tests/unit/test_client_webmcp.py"><img alt="Tests: package tests" src="https://img.shields.io/static/v1?label=Tests&amp;message=package%20tests&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_client_webmcp/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_client_webmcp/tests/unit/test_client_webmcp.py"><img alt="Evidence: source and tests" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20tests&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Discover document tools and invoke retained WebMCP handles.

### Why This Package

Use WebMCPClient to integrate webmcp with the SDK through its clients namespace.

### When to Use

Discover document tools and invoke retained WebMCP handles in a Python application.

### Features

- Discover document tools and invoke retained WebMCP handles.
- Load WebMCPClient through the swarmauri.clients entry point.

### Non-Goals

The caller supplies credentials and determines which operations are authorized.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15 and install the package in the environment running the agent.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_client_webmcp` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_client_webmcp` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_client_webmcp` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_client_webmcp
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_client_webmcp/docs/readme/quick_start.py).

```python
from swarmauri_client_webmcp import WebMCPClient

print(WebMCPClient.__name__)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints WebMCPClient without opening a network connection.

---

## Usage

### Common Workflows

Discover document tools and invoke retained WebMCP handles.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_client_webmcp/docs/readme/usage.py).

```python
from swarmauri_client_webmcp import WebMCPClient


async def tools(page):
    client = WebMCPClient(page=page)
    try:
        if await client.available():
            return [tool.name for tool in await client.list_tools()]
        return []
    finally:
        await client.close()
```
<!-- readme-standards:end example.usage -->

### Configuration

Import WebMCPClient from swarmauri_client_webmcp. See the package tests for a complete invocation.

### Error Handling

Handle validation errors before retrying. Check the outcome of writes before repeating them.

### Best Practices

Keep live connections local to the task and limit access to trusted endpoints.

---

## Package Boundary

### What It Owns

Discover document tools and invoke retained WebMCP handles.

### Public API and Import Surfaces

Import `WebMCPClient` directly from `swarmauri_client_webmcp`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.clients` → `WebMCPClient` → `swarmauri_client_webmcp:WebMCPClient`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

Supply runtime dependencies in application code.

### Protocol Consumers

SDK applications can use the swarmauri.clients interface.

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

Set `SWARMAURI_NATIVE_WEBMCP=1` to run the native integration test in an
isolated Chrome process with WebMCP testing enabled. It registers an echo
tool on a locally fulfilled HTTPS page and invokes the discovered handle.
Set `SWARMAURI_CHROME=chrome` to exercise the separate simulated document
and tool-change fixture. Both tests require Chrome on the host.

Run `uv run --package swarmauri_client_webmcp pytest tests/unit/test_client_webmcp.py` from this package.

### Certification Status

No independent certification is claimed.

### Evidence

See tests/unit/test_client_webmcp.py for executable checks.

---

## FAQ

### Why

Discover document tools and invoke retained WebMCP handles.

### How

Instantiate WebMCPClient directly in the consuming application.

### When

Use this integration when your workflow needs client webmcp support.

---

## Documentation and Related Packages

### More Documentation

See [WebMCPClient](./swarmauri_client_webmcp/WebMCPClient.py) for supported methods and configuration.

### Related Packages

`swarmauri_base` supplies the component bases. `swarmauri_core` defines the interfaces.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_client_webmcp](https://pypi.org/project/swarmauri_client_webmcp/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Submit changes through the [Swarmauri contribution guide](../../../AGENTS.md).

### Development Setup

From the repository root, run `uv run --directory pkgs --package swarmauri_client_webmcp pytest 50-community/swarmauri_client_webmcp/tests`.

### Notes for Maintainers

Run the WebMCPClient tests before modifying the public API.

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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_client_webmcp/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_client_webmcp/NOTICE) for attribution.
<!-- readme-standards:end notices -->
