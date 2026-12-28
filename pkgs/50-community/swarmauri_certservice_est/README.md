# swarmauri_certservice_est

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_certservice_est</strong></p>
<p align="center">Enroll externally signed certificate requests over HTTPS with EST and inspect pending or issued orders.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_certservice_est/"><img alt="pypi: swarmauri_certservice_est unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_certservice_est%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_est/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_est/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_est/pyproject.toml"><img alt="Layer: community" src="https://img.shields.io/static/v1?label=Layer&amp;message=community&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_est/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_est/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_est/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_certservice_est/"><img alt="pypi downloads: swarmauri_certservice_est: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_certservice_est%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_est/README.md"><img alt="README hits: swarmauri_certservice_est" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/50-community/swarmauri_certservice_est/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_est/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_est/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Enroll externally signed certificate requests over HTTPS with EST and inspect pending or issued orders.

### Why This Package

Submit a signed PKCS#10 request without giving the issuer access to the signing key.

### When to Use

Your TLS-authenticated EST server accepts simpleenroll or simplereenroll.

### Features

- Send base64 DER and decode a certificates-only response.
- Bind the leaf to the requested key and order the chain.
- Expose Retry-After for caller-controlled retries.

### Non-Goals

The adapter does not grant trust, poll orders, perform server key generation or implement vendor registration and revocation.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. The examples run offline. Your TLS-authenticated EST server accepts simpleenroll or simplereenroll.

### Installation

This package is under development. Install from this checkout until a distribution is published.

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_certservice_est` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_certservice_est` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_certservice_est` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_certservice_est
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

Inspect the supported operations without opening a connection.

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_est/docs/readme/quick_start.py).

```python
from unittest.mock import Mock
from swarmauri_core.transports import IHttpClient
from swarmauri_certservice_est import EstCertService

service = EstCertService(
    client=Mock(spec=IHttpClient), origin="https://ca.example"
)
print(service.supports())
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The feature list includes submit_csr.

---

## Usage

### Common Workflows

The pending example prints 60 seconds. For a live request call submit_csr or renew_certificate with a PEM or DER CSR. On 202 preserve the exact request, wait the indicated interval and refresh any one-use authorization before resubmission. On issuance validate order.chain independently before use.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_est/docs/readme/usage.py).

```python
"""Simulate a pending EST request with an offline transport."""

import asyncio
from contextlib import asynccontextmanager
from unittest.mock import Mock
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from swarmauri_base.certs import EnrollmentStatus
from swarmauri_core.transports import IHttpClient
from swarmauri_certservice_est import EstCertService


@asynccontextmanager
async def pending(*args, **kwargs):
    yield Mock(status_code=202, headers={"Retry-After": "60"})


client = Mock(spec=IHttpClient)
client.astream = pending
service = EstCertService(
    client=client, origin="https://ca.example", label="c2pa-l1"
)
key = ec.generate_private_key(ec.SECP256R1())
csr = (
    x509.CertificateSigningRequestBuilder()
    .subject_name(x509.Name([]))
    .sign(key, hashes.SHA256())
)
order = asyncio.run(
    service.submit_csr(csr.public_bytes(serialization.Encoding.DER))
)
assert order.status == EnrollmentStatus.PENDING
print(order.retry_after)
```
<!-- readme-standards:end example.usage -->

### Configuration

Inject a dedicated TLS-verifying IHttpClient with authentication and timeouts. Configure the HTTPS origin and optional single path label. Use cacerts only for candidate CA certificates. The order ID is a local request digest.

### Error Handling

Treat missing evidence, invalid responses and transport failures as a failed operation. Do not retry ambiguous requests automatically.

### Best Practices

Keep credentials out of logs. Independently verify key and trust inputs before activation.

---

## Package Boundary

### What It Owns

The transport streams responses up to one MiB. Unrelated certificates, key mismatches and ambiguous paths are rejected. Responses cannot override local trust anchors.

### Public API and Import Surfaces

Import EstCertService directly from swarmauri_certservice_est.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.cert_services` → `EstCertService` → `swarmauri_certservice_est:EstCertService`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

Use a dedicated IHttpClient that streams bytes and authenticates only to the configured origin.

### Protocol Consumers

This CertServiceBase implementation advertises submit_csr through supports().

### Extensions

Configure vendor-specific authorization outside the client. Use separate clients for different CAs.

---

## Operations and Readiness

### Operational Requirements

Ensure the enrollment worker has the correct client certificate or temporary authorization before submission.

### Health and Observability

Monitor request latency and failure counts. Keep payloads, tokens and response bodies out of logs.

### Security and Resource Limits

Responses are bounded to one MiB and 64 unique certificates. Set a transport timeout and disable automatic retries.

### Compatibility

The adapter supports simple enrollment over HTTPS with DER inputs encoded in base64.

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

A local request digest lets the caller correlate a pending response with the same signed request.

### How

Call cacerts to inspect the offered CA set. Verify all candidate anchors independently.

### When

Renew before expiration with an authenticated client that has re-enrollment privileges.

---

## Documentation and Related Packages

### More Documentation

[EST](https://www.rfc-editor.org/rfc/rfc7030) and [wire encoding](https://www.rfc-editor.org/rfc/rfc8951)

### Related Packages

swarmauri_core provides the certificate contracts. swarmauri_base provides the certificate service base.

### Project Links

<!-- readme-standards:begin project-links -->
- [Documentation](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/50-community/swarmauri_certservice_est)
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_certservice_est](https://pypi.org/project/swarmauri_certservice_est/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Submit a focused change with unit tests for the affected request or response behavior.

### Development Setup

From pkgs run uv run --package swarmauri_certservice_est --directory 50-community/swarmauri_certservice_est pytest.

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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_est/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_est/NOTICE) for attribution.
<!-- readme-standards:end notices -->
