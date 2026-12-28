# swarmauri_authoritystrategy_broker

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_authoritystrategy_broker</strong></p>
<p align="center">Acquire delegated credentials through a remote authorization broker.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_authoritystrategy_broker/"><img alt="pypi: swarmauri_authoritystrategy_broker unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_authoritystrategy_broker%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_authoritystrategy_broker/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_authoritystrategy_broker/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_authoritystrategy_broker/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_authoritystrategy_broker/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_authoritystrategy_broker/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_authoritystrategy_broker/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_authoritystrategy_broker/"><img alt="pypi downloads: swarmauri_authoritystrategy_broker: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_authoritystrategy_broker%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_authoritystrategy_broker/README.md"><img alt="README hits: swarmauri_authoritystrategy_broker" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_authoritystrategy_broker/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_authoritystrategy_broker/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_authoritystrategy_broker/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Acquire delegated credentials through a remote authorization broker.

### Why This Package

Agents can request short-lived credentials without loading a signing key or accessing the grant database.

### When to Use

Use `BrokerAuthorityStrategy` when the application needs this behavior independently of a workflow.

### Features

- Acquire delegated credentials through a remote authorization broker.
- Inject an authenticated HTTP client. On the server pass the verified caller identity to DelegationBroker. Keep the signing service and task store inside the broker.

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
`swarmauri_authoritystrategy_broker` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_authoritystrategy_broker` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_authoritystrategy_broker` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_authoritystrategy_broker
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

Confirm the public import before configuring the application.

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_authoritystrategy_broker/docs/readme/quick_start.py).

```python
from swarmauri_authoritystrategy_broker import BrokerAuthorityStrategy

print(BrokerAuthorityStrategy.__name__)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The script prints `BrokerAuthorityStrategy`.

---

## Usage

### Common Workflows

Inject an authenticated HTTP client. On the server pass the verified caller identity to DelegationBroker. Keep the signing service and task store inside the broker.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_authoritystrategy_broker/docs/readme/usage.py).

```python
from swarmauri_authoritystrategy_broker import (
    BrokerAuthorityStrategy,
    BrokerVerifier,
)


def connect(authenticated_client):
    return (
        BrokerAuthorityStrategy(client=authenticated_client),
        BrokerVerifier(authenticated_client),
    )
```
<!-- readme-standards:end example.usage -->

### Configuration

Mount /issue and /verify on the broker. The recipient map binds each service to a verified workload name and token audience.

### Error Handling

Propagate errors to the caller. Before retrying an operation, check whether the receiving service already completed it.

### Best Practices

Keep authenticated context outside model input. Avoid logging raw messages or bearer tokens.

---

## Package Boundary

### What It Owns

The broker reconstructs the actor from the transport identity and validates the task against the parent grant.

### Public API and Import Surfaces

Import `BrokerAuthorityStrategy` from `swarmauri_authoritystrategy_broker`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.authority_strategies` → `BrokerAuthorityStrategy` → `swarmauri_authoritystrategy_broker:BrokerAuthorityStrategy`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

BrokerAuthorityStrategy and BrokerVerifier consume IHttpClient. DelegationBroker requires the server-side delegation and token services.

### Protocol Consumers

Applications and agent workflows can use this package directly.

### Extensions

Supply alternate implementations of the injected dependencies when testing.

---

## Operations and Readiness

### Operational Requirements

Require mutually authenticated HTTPS on both routes. Derive the peer from the validated certificate and never trust a caller-supplied identity header.

### Health and Observability

Record outcomes and durations without logging credential material.

### Security and Resource Limits

Bound requests and restrict access to configured destinations. Use authenticated transports across process boundaries.

### Compatibility

Supported Python versions range from 3.11 through 3.15.

---

## Verification

### Tests

Run `uv run --package swarmauri_authoritystrategy_broker pytest` from the member directory.

### Certification Status

No independent certification has been issued.

### Evidence

The unit tests in `tests/unit` exercise package behavior and the maintained examples.

---

## FAQ

### Why

The broker isolates credential issuance from model execution.

### How

Why verify twice? The recipient checks token claims and then requests live grant validation before reading a cached result.

### When

Use the quick start to check imports before attempting a live deployment.

---

## Documentation and Related Packages

### More Documentation

See the runnable source under `docs/readme`.

### Related Packages

`swarmauri_base`, `swarmauri_core`, `swarmauri_permission_default`, `swarmauri_invocationrecords_default`, `swarmauri_invocationendpoint_default`, `swarmauri_authoritystrategy_delegated`.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_authoritystrategy_broker](https://pypi.org/project/swarmauri_authoritystrategy_broker/)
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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_authoritystrategy_broker/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_authoritystrategy_broker/NOTICE) for attribution.
<!-- readme-standards:end notices -->
