# swarmauri_certs_c2pa

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_certs_c2pa</strong></p>
<p align="center">Validate C2PA Level 1 ES256 claim certificates against pinned product identities, trust anchors and OCSP evidence.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_certs_c2pa/"><img alt="pypi: swarmauri_certs_c2pa unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_certs_c2pa%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certs_c2pa/pyproject.toml"><img alt="Source version: 0.2.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certs_c2pa/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certs_c2pa/pyproject.toml"><img alt="Layer: community" src="https://img.shields.io/static/v1?label=Layer&amp;message=community&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certs_c2pa/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certs_c2pa/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certs_c2pa/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_certs_c2pa/"><img alt="pypi downloads: swarmauri_certs_c2pa: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_certs_c2pa%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certs_c2pa/README.md"><img alt="README hits: swarmauri_certs_c2pa" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/50-community/swarmauri_certs_c2pa/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certs_c2pa/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certs_c2pa/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Validate C2PA Level 1 ES256 claim certificates against pinned product identities, trust anchors and OCSP evidence.

### Why This Package

Check a candidate signing credential against a previously approved product and key before deployment.

### When to Use

Your product requires a Level 1 P-256 claim leaf and independently supplied trust and status evidence.

### Features

- Compare the subject, CPL UUID and pinned SPKI.
- Validate the chain with OpenSSL and enforce the Level 1 usage, policy and assurance fields.
- Verify a signed leaf OCSP response offline.

### Non-Goals

This admission check does not establish program eligibility, inspect media, fetch trust lists or validate timestamps. It checks leaf revocation. Manage CA status and trust-list freshness separately.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. The examples run offline. Your product requires a Level 1 P-256 claim leaf and independently supplied trust and status evidence.

### Installation

This package is under development. Install from this checkout until a distribution is published.

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_certs_c2pa` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_certs_c2pa` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_certs_c2pa` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_certs_c2pa
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

Inspect the supported operations without opening a connection.

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certs_c2pa/docs/readme/quick_start.py).

```python
from swarmauri_certs_c2pa import C2paCertService

service = C2paCertService(
    product="Example",
    organization="Example Org",
    country="US",
    record_id="c92fe8f7-f828-45f4-9420-f068c5186692",
    public_key_der=b"example",
)
print(service.supports())
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The feature list includes verify.

---

## Usage

### Common Workflows

The offline example prints missing_trust_or_status. Call verify_cert with a candidate leaf, intermediates, trust_roots and opts={'ocsp_der': response}. Supply one PEM or DER certificate per entry. Require valid to be true before activation.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certs_c2pa/docs/readme/usage.py).

```python
"""Check the fail-closed result when no status evidence is supplied."""

import asyncio
from cryptography.hazmat.primitives import serialization as ser
from cryptography.hazmat.primitives.asymmetric import ec
from swarmauri_certs_c2pa import C2paCertService

key = ec.generate_private_key(ec.SECP256R1()).public_key()
service = C2paCertService(
    product="Example",
    organization="Example Org",
    country="US",
    record_id="c92fe8f7-f828-45f4-9420-f068c5186692",
    public_key_der=key.public_bytes(
        ser.Encoding.DER, ser.PublicFormat.SubjectPublicKeyInfo
    ),
)
result = asyncio.run(service.verify_cert(b""))
assert not result["valid"]
print(result["reason"])
```
<!-- readme-standards:end example.usage -->

### Configuration

Set product, organization, country, optional unit, record_id and public_key_der using independently approved inputs. Supply DER SubjectPublicKeyInfo. Use current C2PA claim anchors only. Revocation cannot be disabled.

### Error Handling

Treat missing evidence, invalid responses and transport failures as a failed operation. Do not retry ambiguous requests automatically.

### Best Practices

Keep credentials out of logs. Independently verify key and trust inputs before activation.

---

## Package Boundary

### What It Owns

OpenSSL builds a path to an explicit anchor. The profile checks the product identity and usage. The OCSP verifier checks one signed status with nextUpdate and a seven-day age limit.

### Public API and Import Surfaces

Import C2paCertService directly from swarmauri_certs_c2pa.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.cert_services` → `C2paCertService` → `swarmauri_certs_c2pa:C2paCertService`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

Provide trusted configuration and certificate bytes. No HTTP client is required for offline checks.

### Protocol Consumers

This CertServiceBase implementation advertises verify through supports().

### Extensions

Support for other assurance levels or algorithms requires a separate reviewed profile.

---

## Operations and Readiness

### Operational Requirements

Refresh anchor lists and collect status evidence before calling the verifier.

### Health and Observability

Monitor request latency and failure counts. Keep payloads, tokens and response bodies out of logs.

### Security and Resource Limits

Use only trusted caller configuration for check_time and trust_roots. Never promote an anchor supplied by the candidate.

### Compatibility

Supports the P-256 Level 1 profile with an explicit, nonempty status response.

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

A valid path alone cannot establish that the credential belongs to the expected product.

### How

Parse the leaf to inspect its fingerprint. Use verify_cert for the admission decision.

### When

Check every replacement before switching an active key and certificate pair.

---

## Documentation and Related Packages

### More Documentation

[Level 1 certificate profile](https://github.com/c2pa-org/conformance-public/blob/a17e377ed0c52887191de2b740602c6e0e585687/docs/v0.2/cert-profiles/claimSigningLeaf.al1.cert.yaml)

### Related Packages

swarmauri_core provides the certificate contracts. swarmauri_base provides the certificate service base.

### Project Links

<!-- readme-standards:begin project-links -->
- [Documentation](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/50-community/swarmauri_certs_c2pa)
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_certs_c2pa](https://pypi.org/project/swarmauri_certs_c2pa/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Submit a focused change with unit tests for the affected request or response behavior.

### Development Setup

From pkgs run uv run --package swarmauri_certs_c2pa --directory 50-community/swarmauri_certs_c2pa pytest.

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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certs_c2pa/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_certs_c2pa/NOTICE) for attribution.
<!-- readme-standards:end notices -->
