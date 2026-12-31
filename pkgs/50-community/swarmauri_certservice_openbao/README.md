# swarmauri_certservice_openbao

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_certservice_openbao</strong></p>
<p align="center">Generate and verify P-256, P-384 and P-521 CSRs using version-pinned OpenBao Transit keys without exporting private material.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_certservice_openbao/"><img alt="pypi: swarmauri_certservice_openbao unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_certservice_openbao%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_openbao/pyproject.toml"><img alt="Source version: 0.2.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_openbao/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_openbao/pyproject.toml"><img alt="Layer: community" src="https://img.shields.io/static/v1?label=Layer&amp;message=community&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_openbao/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_openbao/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_openbao/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_certservice_openbao/"><img alt="pypi downloads: swarmauri_certservice_openbao: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_certservice_openbao%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_openbao/README.md"><img alt="README hits: swarmauri_certservice_openbao" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/50-community/swarmauri_certservice_openbao/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_openbao/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_openbao/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Generate and verify P-256, P-384 and P-521 CSRs using version-pinned OpenBao Transit keys without exporting private material.

### Why This Package

Bind a certificate request to a specific remote key while keeping the enrollment client separate from the runtime signer.

### When to Use

You have an approved P-256, P-384 or P-521 Transit key, its independently recorded public key and permission for the CSR endpoint.

### Features

- Generate empty or named subjects.
- Compare the returned signature, subject and public key with local expectations.
- Return DER or PEM without requesting private material.

### Non-Goals

The native CSR operation does not issue certificates or rotate keys. SANs, challenge passwords and custom extensions are unsupported.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. The examples run offline. You have an approved P-256, P-384 or P-521 Transit key, its independently recorded public key and permission for the CSR endpoint.

### Installation

This package is under development. Install from this checkout until a distribution is published.

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_certservice_openbao` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_certservice_openbao` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_certservice_openbao` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_certservice_openbao
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

Inspect the supported operations without opening a connection.

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_openbao/docs/readme/quick_start.py).

```python
from unittest.mock import Mock
from swarmauri_core.transports import IHttpClient
from swarmauri_certservice_openbao import OpenBaoCertService

service = OpenBaoCertService(
    client=Mock(spec=IHttpClient),
    vault="https://bao.example",
    name="media",
    version_number=1,
)
print(service.supports())
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The feature list includes csr.

---

## Usage

### Common Workflows

The offline fixture returns a signed request and prints Pinned CSR verified. For live use replace the fixture with the pinned SPKI and a dedicated authenticated IHttpClient.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_openbao/docs/readme/usage.py).

```python
"""Offline transport fixture. Replace the mock with an enrollment client."""

import asyncio
from unittest.mock import Mock
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from swarmauri_base.crypto import CryptoKeyRef as KeyRef
from swarmauri_base.crypto.enums import ExportPolicy, KeyType, KeyUse
from swarmauri_core.transports import IHttpClient
from swarmauri_certservice_openbao import OpenBaoCertService

fixture = ec.generate_private_key(ec.SECP256R1())
public = fixture.public_key().public_bytes(
    serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo
)
key = KeyRef(
    "media", 1, KeyType.EC, (KeyUse.SIGN,), ExportPolicy.NONE, public=public
)
csr = (
    x509.CertificateSigningRequestBuilder()
    .subject_name(x509.Name([]))
    .sign(fixture, hashes.SHA256())
)
client = Mock(spec=IHttpClient)
reply = client.arequest.return_value = Mock(status_code=200)
reply.json.return_value = {
    "data": {"csr": csr.public_bytes(serialization.Encoding.PEM).decode()}
}
service = OpenBaoCertService(
    client=client, vault="https://bao.example", name="media", version_number=1
)
result = asyncio.run(service.create_csr(key, {}, output_der=True))
assert result == csr.public_bytes(serialization.Encoding.DER)
print("Pinned CSR verified")
```
<!-- readme-standards:end example.usage -->

### Configuration

Set vault to an HTTPS origin and pin name and version_number. Supply KeyRef.public as PEM or DER with ExportPolicy.NONE. Use the default transit mount and authorize only POST /v1/transit/keys/NAME/csr.

### Error Handling

Treat missing evidence, invalid responses and transport failures as a failed operation. Do not retry ambiguous requests automatically.

### Best Practices

Keep credentials out of logs. Independently verify key and trust inputs before activation.

---

## Package Boundary

### What It Owns

A named request uses a disposable template key. Transit replaces it with the selected public key and signs inside the service. The client checks the returned request.

### Public API and Import Surfaces

Import OpenBaoCertService directly from swarmauri_certservice_openbao.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.cert_services` → `OpenBaoCertService` → `swarmauri_certservice_openbao:OpenBaoCertService`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

Provide an authenticated IHttpClient with finite timeouts and TLS verification enabled.

### Protocol Consumers

This CertServiceBase implementation advertises csr through supports().

### Extensions

Keep custom PKCS#10 extensions outside this profile until their round trip can be verified.

---

## Operations and Readiness

### Operational Requirements

The operator must grant the CSR operation on one key. No export, rotation or administrative policy is needed.

### Health and Observability

Monitor request latency and failure counts. Keep payloads, tokens and response bodies out of logs.

### Security and Resource Limits

Limit the transit request at the transport boundary. The adapter accepts at most 65,536 characters of CSR text.

### Compatibility

A non-derived ecdsa-p256 key must support the Transit CSR operation.

---

## Verification

### Tests

Run pytest in this package for offline checks and entry-point discovery.

### Certification Status

No independent certification is claimed.

### Evidence

See tests/unit/test_service.py and tests/unit/test_readme_sources.py.

---

## FAQ

### Why

A key version protects a caller from silently switching to a newer signing identity.

### How

Obtain the SubjectPublicKeyInfo from approved metadata and store it on KeyRef.public.

### When

After rotation update both the configured version and the public pin in a reviewed change.

---

## Documentation and Related Packages

### More Documentation

[OpenBao CSR API](https://openbao.org/docs/api/secret/transit/#sign-csr)

### Related Packages

swarmauri_core provides the certificate contracts. swarmauri_base provides the certificate service base.

### Project Links

<!-- readme-standards:begin project-links -->
- [Documentation](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/50-community/swarmauri_certservice_openbao)
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_certservice_openbao](https://pypi.org/project/swarmauri_certservice_openbao/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Submit a focused change with unit tests for the affected request or response behavior.

### Development Setup

From pkgs run uv run --package swarmauri_certservice_openbao --directory 50-community/swarmauri_certservice_openbao pytest.

### Notes for Maintainers

Render the README after updating examples. Exercise negative cases before release.

---

## Governance

### Ownership and Decision Making

Community contributions follow Swarmauri SDK maintainer review.

### Standards and Policies

Follow the SDK contribution guide, package README policy and security reporting process.

### Lifecycle and Migration

This community component is in planning. Review compatibility before upgrading.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_openbao/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_openbao/NOTICE) for attribution.
<!-- readme-standards:end notices -->
