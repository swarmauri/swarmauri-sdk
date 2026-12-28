# swarmauri-demo-http-ip-trust

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri-demo-http-ip-trust</strong></p>
<p align="center">Verify a loopback IP certificate, JWT and signed request and response over HTTPS.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri-demo-http-ip-trust/"><img alt="pypi: swarmauri-demo-http-ip-trust unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri-demo-http-ip-trust%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_http_ip_trust/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_http_ip_trust/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_http_ip_trust/pyproject.toml"><img alt="Layer: demos" src="https://img.shields.io/static/v1?label=Layer&amp;message=demos&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_http_ip_trust/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_http_ip_trust/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_http_ip_trust/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri-demo-http-ip-trust/"><img alt="pypi downloads: swarmauri-demo-http-ip-trust: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri-demo-http-ip-trust%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_http_ip_trust/README.md"><img alt="README hits: swarmauri-demo-http-ip-trust" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/90-demos/swarmauri_demo_http_ip_trust/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_http_ip_trust/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_http_ip_trust/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Verify a loopback IP certificate, JWT and signed request and response over HTTPS.

From this directory, run

```sh
uv run --locked demo-http-ip-trust
```

### Why This Package

Avoid adding a test CA to the machine trust store. The client trusts a single temporary certificate.

### When to Use

Use this project to check http ip trust behavior against the local SDK checkout.

### Features

Verify a loopback IP certificate, JWT and signed request and response over HTTPS.

### Non-Goals

This example does not provision production accounts, keys or infrastructure.

---

## Getting Started

### Prerequisites

Python 3.11–3.15 and uv. Use the bundled test secret only on loopback.

### Installation

Use the checkout command above to resolve sibling SDK packages. For pip, provide the matching wheels with `python -m pip install --find-links PATH_TO_WHEELS .`.

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri-demo-http-ip-trust` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri-demo-http-ip-trust` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri-demo-http-ip-trust` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri-demo-http-ip-trust
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

Check the installed import before starting the full run.

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_http_ip_trust/docs/readme/quick_start.py).

```python
from swarmauri_demo_http_ip_trust.demo import main

print(main.__name__)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The snippet prints the name of the installed entry function.

---

## Usage

### Common Workflows

A temporary server listens on 127.0.0.1. Inspect the JSON for status 200, the IP subject alternative name and verified response signature.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_http_ip_trust/docs/readme/usage.py).

```python
from swarmauri_demo_http_ip_trust.demo import main

if __name__ == "__main__":
    raise SystemExit(main())
```
<!-- readme-standards:end example.usage -->

### Configuration

Use the bundled test secret only on loopback.

### Error Handling

Check the first exception and the prerequisites above. Use `uv sync` from the project folder to rebuild the environment.

### Best Practices

Use disposable data. Keep credentials out of the checkout.

---

## Package Boundary

### What It Owns

The application owns the scenario inputs and the command that starts this run.

### Public API and Import Surfaces

Use `demo-http-ip-trust` after installation.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `console_scripts` → `demo-http-ip-trust` → `swarmauri_demo_http_ip_trust.demo:main`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

`swarmauri_base`, `swarmauri_certs_self_signed`, `swarmauri_certs_x509verify`, `swarmauri_cipher_suite_tls13`, `swarmauri_core`, `swarmauri_standard.records.crypto`, `swarmauri_middleware_httpsig`, `swarmauri_signing_ecdsa`, `swarmauri_signing_ed25519`, `swarmauri_signing_hmac`, `swarmauri_signing_jws`, `swarmauri_signing_rsa`, `swarmauri_tokens_jwt`.

### Protocol Consumers

The command invokes the SDK directly. See [the application](src/swarmauri_demo_http_ip_trust/demo.py) for the call sequence.

### Extensions

Keep provider configuration in the calling application.

---

## Operations and Readiness

### Operational Requirements

The server and client run in separate threads. Both should stop before the temporary directory closes.

### Health and Observability

A successful response includes status_code 200 and response_jws_verified true.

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

How do I run it? Use `uv run --locked demo-http-ip-trust`.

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
- [pypi: swarmauri-demo-http-ip-trust](https://pypi.org/project/swarmauri-demo-http-ip-trust/)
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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_http_ip_trust/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/90-demos/swarmauri_demo_http_ip_trust/NOTICE) for attribution.
<!-- readme-standards:end notices -->
