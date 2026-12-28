# swarmauri_certservice_sslcom

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_certservice_sslcom</strong></p>
<p align="center">Submit and track externally signed certificate requests with SSL.com Web Services.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_certservice_sslcom/"><img alt="pypi: swarmauri_certservice_sslcom unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_certservice_sslcom%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_sslcom/pyproject.toml"><img alt="Source version: 0.2.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_sslcom/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_sslcom/pyproject.toml"><img alt="Layer: community" src="https://img.shields.io/static/v1?label=Layer&amp;message=community&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_sslcom/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_sslcom/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_sslcom/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_certservice_sslcom/"><img alt="pypi downloads: swarmauri_certservice_sslcom: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_certservice_sslcom%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_sslcom/README.md"><img alt="README hits: swarmauri_certservice_sslcom" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/50-community/swarmauri_certservice_sslcom/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_sslcom/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_sslcom/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Submit and track externally signed certificate requests with SSL.com Web Services.

### Why This Package

Submit a signed PKCS#10 request without giving the issuer access to the signing key.

### When to Use

Your SSL.com account has SWS access.

### Features

- Create a sandbox or production order using a configured product.
- Track pending requests and bind issued certificates to the CSR.
- Gate whole-order revocation by explicit reference.

### Non-Goals

The adapter does not grant public trust or register a conforming product.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. The examples run offline. Your SSL.com account has SWS access.

### Installation

This package is under development. Install from this checkout until a distribution is published.

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_certservice_sslcom` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_certservice_sslcom` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_certservice_sslcom` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_certservice_sslcom
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

Inspect the supported operations without opening a connection.

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_sslcom/docs/readme/quick_start.py).

```python
"""Offline example with a disposable subscriber key."""

from unittest.mock import Mock
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from swarmauri_core.transports import IHttpClient
from swarmauri_certservice_sslcom import SslComCertService

key = ec.generate_private_key(ec.SECP256R1())
csr = (
    x509.CertificateSigningRequestBuilder()
    .subject_name(x509.Name([]))
    .sign(key, hashes.SHA256())
    .public_bytes(serialization.Encoding.DER)
)
client = Mock(spec=IHttpClient)
service = SslComCertService(
    client=client,
    request_der=csr,
    account_key="example",
    secret_key="example",
    product="example",
    period=365,
)
print(service.supports())
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints the configured capabilities.

---

## Usage

### Common Workflows

Keep the returned order_id and original CSR for get_order and retrieve_certificate. Check status after an ambiguous response before placing another order.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_sslcom/docs/readme/usage.py).

```python
"""Offline example with a disposable subscriber key."""

import asyncio
from unittest.mock import Mock
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from swarmauri_core.transports import IHttpClient
from swarmauri_certservice_sslcom import SslComCertService

key = ec.generate_private_key(ec.SECP256R1())
csr = (
    x509.CertificateSigningRequestBuilder()
    .subject_name(x509.Name([]))
    .sign(key, hashes.SHA256())
    .public_bytes(serialization.Encoding.DER)
)
client = Mock(spec=IHttpClient)
service = SslComCertService(
    client=client,
    request_der=csr,
    account_key="example",
    secret_key="example",
    product="example",
    period=365,
)
client.arequest.return_value = Mock(status_code=200)
client.arequest.return_value.json.return_value = {
    "ref": "co-example",
    "order_status": "validation required",
}
print(asyncio.run(service.submit_csr(csr)).order_id)
```
<!-- readme-standards:end example.usage -->

### Configuration

Use a TLS client, account and secret keys, a provider-confirmed product ID, period in days, registrant fields and request_der. The sandbox is the default. A production order may incur charges. Confirm C2PA product eligibility with SSL.com before enabling production. Setting revoke_entire_order to a specific reference enables revocation of every certificate on that order.

### Error Handling

Treat missing evidence, invalid responses and transport failures as a failed operation. Do not retry ambiguous requests automatically.

### Best Practices

Keep credentials out of logs. Independently verify key and trust inputs before activation.

---

## Package Boundary

### What It Owns

The shared enrollment utilities validate the signed CSR and link the returned leaf to its key. Independently validate the chain, C2PA profile and revocation status before activation.

### Public API and Import Surfaces

Import SslComCertService directly from swarmauri_certservice_sslcom.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.cert_services` → `SslComCertService` → `swarmauri_certservice_sslcom:SslComCertService`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

Use a dedicated authenticated client for any network operation.

### Protocol Consumers

Call supports() to inspect the available enrollment capabilities.

### Extensions

Configure vendor-specific authorization outside the client. Use separate clients for different CAs.

---

## Operations and Readiness

### Operational Requirements

Ensure the enrollment worker has the correct client certificate or temporary authorization before submission.

### Health and Observability

Monitor request latency and failure counts. Keep payloads, tokens and response bodies out of logs.

### Security and Resource Limits

Limit response sizes at the transport boundary. Disable redirects and automatic retries.

### Compatibility

The package accepts externally generated PKCS#10 requests. Private key generation stays with the subscriber.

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

Keep the original request with the order reference to investigate a failed enrollment.

### How

Verify the leaf public key against the original signing key before activation.

### When

Plan key rotation before expiry and check the provider policy for renewal requirements.

---

## Documentation and Related Packages

### More Documentation

[Provider documentation](https://www.ssl.com/guide/ssl-coms-sws-api-introduction/)

### Related Packages

swarmauri_core provides the certificate contracts. swarmauri_base provides the certificate service base.

### Project Links

<!-- readme-standards:begin project-links -->
- [Documentation](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/50-community/swarmauri_certservice_sslcom)
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_certservice_sslcom](https://pypi.org/project/swarmauri_certservice_sslcom/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Submit a focused change with unit tests for the affected request or response behavior.

### Development Setup

From pkgs run uv run --package swarmauri_certservice_sslcom --directory 50-community/swarmauri_certservice_sslcom pytest.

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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_sslcom/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certservice_sslcom/NOTICE) for attribution.
<!-- readme-standards:end notices -->
