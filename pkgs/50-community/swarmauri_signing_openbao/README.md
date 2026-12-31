# swarmauri_signing_openbao

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_signing_openbao</strong></p>
<p align="center">Sign and verify ES256, ES384 and ES512 payloads using version-pinned OpenBao Transit keys and an injected Swarmauri HTTP transport.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_signing_openbao/"><img alt="pypi: swarmauri_signing_openbao unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_signing_openbao%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_signing_openbao/pyproject.toml"><img alt="Source version: 0.2.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_signing_openbao/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_signing_openbao/pyproject.toml"><img alt="Layer: community" src="https://img.shields.io/static/v1?label=Layer&amp;message=community&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_signing_openbao/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_signing_openbao/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_signing_openbao/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_signing_openbao/"><img alt="pypi downloads: swarmauri_signing_openbao: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_signing_openbao%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_signing_openbao/README.md"><img alt="README hits: swarmauri_signing_openbao" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/50-community/swarmauri_signing_openbao/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_signing_openbao/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_signing_openbao/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

OpenBaoSigner signs raw bytes with a version-pinned EC key and verifies detached signatures through OpenBao Transit.

### Why This Package

An application can keep the private key inside OpenBao while using the same Swarmauri signing interface as other providers.

### When to Use

Use this adapter when a backend already has a Transit key and an authenticated HTTP client dedicated to its OpenBao origin.

### Features

- Bind operations to one key name and positive version.
- Return ASN.1 DER signatures for the Swarmauri signing interface.
- Reject mismatched keys, unsupported policies and unexpected Transit responses.

### Non-Goals

Key provisioning, token renewal, certificate trust and C2PA packaging remain with the caller.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. Live calls require a TLS endpoint with the default transit mount and an ecdsa-p256 key. The examples run offline.

### Installation

This package is under development. Install from this checkout until a distribution is published.

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_signing_openbao` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_signing_openbao` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_signing_openbao` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_signing_openbao
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

Inspect the supported operations without opening a connection.

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_signing_openbao/docs/readme/quick_start.py).

```python
from unittest.mock import Mock
from swarmauri_core.transports import IHttpClient
from swarmauri_signing_openbao import OpenBaoSigner

signer = OpenBaoSigner(
    client=Mock(spec=IHttpClient),
    vault="https://bao.example",
    name="publisher",
    version_number=1,
)
print(signer.supports())
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The output lists sign_bytes and verify_bytes with ES256.

---

## Usage

### Common Workflows

Inject an authenticated client to sign bytes. The example prints DER using a synthetic transport response. Replace the mock and example hostname together before live use.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_signing_openbao/docs/readme/usage.py).

```python
import asyncio
from unittest.mock import Mock
from swarmauri_base.crypto.enums import ExportPolicy, KeyType, KeyUse
from swarmauri_base.crypto import CryptoKeyRef as KeyRef
from swarmauri_core.transports import IHttpClient
from swarmauri_signing_openbao import OpenBaoSigner


async def publish(client: IHttpClient, document: bytes):
    provider = OpenBaoSigner(
        client=client,
        vault="https://bao.example",
        name="publisher",
        version_number=1,
    )
    key = KeyRef("publisher", 1, KeyType.EC, (KeyUse.SIGN,), ExportPolicy.NONE)
    return await provider.sign_bytes(key, document, alg="ES256")


# Offline example using a synthetic response for transport testing only.
client = Mock(spec=IHttpClient)
client.arequest.return_value = Mock()
response = client.arequest.return_value
response.status_code = 200
response.json.return_value = {"data": {"signature": "vault:v1:MAYCAQECAQE="}}
print(asyncio.run(publish(client, b"example"))[0].format)
```
<!-- readme-standards:end example.usage -->

### Configuration

Pass client, vault, name and version_number. Configure TLS validation, authentication headers and finite timeouts on the client. Pin `algorithm` to ES256 (P-256, default), ES384 (P-384) or ES512 (P-521) and pass the same `alg` to sign_bytes.

### Error Handling

A mismatched signature returns false. Transport failures propagate. Reject the operation if Transit fails or the version differs.

### Best Practices

Keep the client dedicated to the approved origin. Give sign-only workloads update access only to transit/sign/KEY/DIGEST. Remote verification requires separate access to transit/verify/KEY/DIGEST.

---

## Package Boundary

### What It Owns

The adapter maps raw bytes and detached signature metadata to Transit requests and checks response framing.

### Public API and Import Surfaces

Import OpenBaoSigner directly from swarmauri_signing_openbao. Supply a material-free EC KeyRef with SIGN usage.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.signings` → `OpenBaoSigner` → `swarmauri_signing_openbao:OpenBaoSigner`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

Pass a Swarmauri IHttpClient such as HttpxClient backed by a dedicated authenticated asynchronous session.

### Protocol Consumers

ISigning consumers receive one detached Signature. Call verify_bytes with the original bytes and the signature sequence for Transit verification.

### Extensions

Use another provider for different algorithms or envelope formats.

---

## Operations and Readiness

### Operational Requirements

Keep OpenBao unsealed. Provision the pinned key version and separate privileges for each application.

### Health and Observability

Monitor request latency and failure counts. Keep payloads, tokens and response bodies out of logs.

### Security and Resource Limits

The adapter buffers inputs and base64 encodes them. Enforce application size limits and never put credentials in the origin URL.

### Compatibility

Allow only the corresponding Transit digest path (sha2-256, sha2-384 or sha2-512) and ASN.1 marshaling. Each instance advertises only its configured algorithm. Supply a PEM or DER public key in `key.public` to check the curve before signing and verify the returned signature locally.

---

## Verification

### Tests

Run pytest from this package. The suite checks origin restrictions, request framing, key policy, verification results and package discovery.

### Certification Status

No independent certification is claimed.

### Evidence

See tests/unit/test_openbao.py and tests/unit/test_readme_sources.py for reproducible offline checks.

---

## FAQ

### Why

A remote signing key lets multiple clients consume a shared service without distributing private key bytes.

### How

The signing response carries a version prefix. The adapter checks that prefix before decoding the detached signature.

### When

On rotation, update the configured version and the matching key reference together. Keep old verifier configurations for historical signatures.

---

## Documentation and Related Packages

### More Documentation

Consult the [OpenBao Transit API](https://openbao.org/api-docs/secret/transit/) for the required policies and key configuration.

### Related Packages

swarmauri_base defines SigningBase. swarmauri_transport_httpx supplies the client adapter.

### Project Links

<!-- readme-standards:begin project-links -->
- [Documentation](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/50-community/swarmauri_signing_openbao)
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_signing_openbao](https://pypi.org/project/swarmauri_signing_openbao/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Submit a focused change with unit tests for the affected request or response behavior.

### Development Setup

From pkgs run uv run --package swarmauri_signing_openbao --directory 50-community/swarmauri_signing_openbao pytest.

### Notes for Maintainers

Regenerate managed README sections after editing either example. Exercise signing and verification on a disposable key before release.

---

## Governance

### Ownership and Decision Making

Community contributions follow Swarmauri SDK maintainer review.

### Standards and Policies

Follow the SDK contribution guide, package README policy and security reporting process.

### Lifecycle and Migration

This planning-stage package is a community provider. Review changes to key version handling before upgrading.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_signing_openbao/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_signing_openbao/NOTICE) for attribution.
<!-- readme-standards:end notices -->
