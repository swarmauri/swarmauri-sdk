# swarmauri_invocationendpoint_default

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_invocationendpoint_default</strong></p>
<p align="center">Admit delegated and workload requests and correlate invocation results.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_invocationendpoint_default/"><img alt="pypi: swarmauri_invocationendpoint_default unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_invocationendpoint_default%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invocationendpoint_default/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invocationendpoint_default/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invocationendpoint_default/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invocationendpoint_default/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invocationendpoint_default/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invocationendpoint_default/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_invocationendpoint_default/"><img alt="pypi downloads: swarmauri_invocationendpoint_default: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_invocationendpoint_default%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invocationendpoint_default/README.md"><img alt="README hits: swarmauri_invocationendpoint_default" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_invocationendpoint_default/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invocationendpoint_default/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invocationendpoint_default/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Admit delegated and workload requests and correlate invocation results.

### Why This Package

Local and HTTP delivery use the same validation and replay handling.

### When to Use

Use `InvocationEndpoint` when the application needs this behavior independently of a workflow.

### Features

- Admit delegated and workload requests and correlate invocation results.
- Bind an endpoint to one receiver and supply the live permission policy, token verifier, task store and checkpoint store. Authenticate incoming connections before calling the endpoint.

### Non-Goals

The host manages credentials, process lifetime and deployment policy.

---

## Getting Started

### Prerequisites

Python 3.11 through 3.15 and the SDK dependencies listed in pyproject.toml.

### Installation

Install from the workspace checkout while this package is unpublished.

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_invocationendpoint_default` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_invocationendpoint_default` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_invocationendpoint_default` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_invocationendpoint_default
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

Confirm the public import before configuring the application.

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invocationendpoint_default/docs/readme/quick_start.py).

```python
from swarmauri_invocationendpoint_default import InvocationEndpoint

print(InvocationEndpoint.__name__)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The script prints `InvocationEndpoint`.

---

## Usage

### Common Workflows

Bind an endpoint to one receiver and supply the live permission policy, token verifier, task store and checkpoint store. Authenticate incoming connections before calling the endpoint.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invocationendpoint_default/docs/readme/usage.py).

```python
from swarmauri_invocationendpoint_default.codec import (
    decode_request,
    encode_request,
)
from swarmauri_invocationrecords_default import InvocationRequest
from swarmauri_permission_default import Permission

request = InvocationRequest(
    "call-1",
    "read-edge",
    "task",
    "read",
    Permission("read", "brief", "studio"),
    {"resource": "brief"},
)
assert decode_request(encode_request(request)) == request
```
<!-- readme-standards:end example.usage -->

### Configuration

Set service and audience to the intended receiver. Filter edges to that service before construction.

### Error Handling

Propagate errors to the caller. Before retrying an operation, check whether the receiving service already completed it.

### Best Practices

Keep authenticated context outside model input. Avoid logging raw messages or bearer tokens.

---

## Package Boundary

### What It Owns

The receiver checks authorization before it looks up a saved result.

### Public API and Import Surfaces

Import `InvocationEndpoint` from `swarmauri_invocationendpoint_default`.

### Entry Points

<!-- readme-standards:begin entry-points -->
This package declares no command-line, GUI, or plugin entry points in its manifest.
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The host supplies a task store, policy, token service, checkpoints and an application callback. Delegated routes also need a verifier.

### Protocol Consumers

Applications and agent workflows can use this package directly.

### Extensions

Supply alternate implementations of the injected dependencies when testing.

---

## Operations and Readiness

### Operational Requirements

Persist checkpoints across restarts to recognize retries. Preserve the invocation ID when replaying a request.

### Health and Observability

Record outcomes and durations without logging credential material.

### Security and Resource Limits

Bound requests and restrict access to configured destinations. Use authenticated transports across process boundaries.

### Compatibility

Supported Python versions range from 3.11 through 3.15.

---

## Verification

### Tests

Run `uv run --package swarmauri_invocationendpoint_default pytest` from the member directory.

### Certification Status

No independent certification has been issued.

### Evidence

The unit tests in `tests/unit` exercise package behavior and the maintained examples.

---

## FAQ

### Why

A shared endpoint keeps both delivery paths consistent.

### How

Why retain the request digest? A reused invocation ID must not identify a different request.

### When

Use the quick start to check imports before attempting a live deployment.

---

## Documentation and Related Packages

### More Documentation

See the runnable source under `docs/readme`.

### Related Packages

`swarmauri_core`, `swarmauri_invocationrecords_default`, `swarmauri_permission_default`, `swarmauri_runcheckpoint_default`.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_invocationendpoint_default](https://pypi.org/project/swarmauri_invocationendpoint_default/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Follow the SDK contribution guide and add tests for changes to the public contract.

### Development Setup

Run `uv sync --group dev` in this directory.

### Notes for Maintainers

Update examples and verify them against the installed package.

---

## Governance

### Ownership and Decision Making

The Swarmauri SDK maintainers review changes through the repository contribution process.

### Standards and Policies

Follow the repository style guide and package-guide-v1 policy.

### Lifecycle and Migration

This is the initial unpublished implementation.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invocationendpoint_default/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invocationendpoint_default/NOTICE) for attribution.
<!-- readme-standards:end notices -->
