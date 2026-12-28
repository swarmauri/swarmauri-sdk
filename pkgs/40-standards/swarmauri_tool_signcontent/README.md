# swarmauri_tool_signcontent

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_tool_signcontent</strong></p>
<p align="center">Sign a configured artifact and send the result to application storage.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_tool_signcontent/"><img alt="pypi: swarmauri_tool_signcontent unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_tool_signcontent%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_tool_signcontent/pyproject.toml"><img alt="Source version: 0.2.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_tool_signcontent/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_tool_signcontent/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_tool_signcontent/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_tool_signcontent/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_tool_signcontent/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_tool_signcontent/"><img alt="pypi downloads: swarmauri_tool_signcontent: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_tool_signcontent%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_tool_signcontent/README.md"><img alt="README hits: swarmauri_tool_signcontent" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_tool_signcontent/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_tool_signcontent/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_tool_signcontent/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Sign a configured artifact and send the result to application storage.

### Why This Package

Configure the artifact and claims before exposing the tool. The store callback receives a SignedArtifact and returns a reference for the caller.

### When to Use

Use SignContentTool in an application that handles signed content.

### Features

- Sign a configured artifact and send the result to application storage.
- Works with the shared Swarmauri Artifact model.

### Non-Goals

Applications decide which issuers to authorize and which claims to accept.

---

## Getting Started

### Prerequisites

Python 3.11 through 3.15. Install swarmauri_provenance_jws to run the example.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_tool_signcontent` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_tool_signcontent` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_tool_signcontent` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_tool_signcontent
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_tool_signcontent/docs/readme/quick_start.py).

```python
from swarmauri_tool_signcontent import SignContentTool

print(SignContentTool.model_fields["description"].default)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The snippet prints the tool description.

---

## Usage

### Common Workflows

Configure the artifact and claims before exposing the tool. The store callback receives a SignedArtifact and returns a reference for the caller. The example prints `signed`.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_tool_signcontent/docs/readme/usage.py).

```python
from swarmauri_tool_signcontent import SignContentTool
from swarmauri_provenance_jws import JwsProvenance

import asyncio
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from swarmauri_standard.records.crypto import CryptoKeyRef as KeyRef
from swarmauri_base.crypto.enums import KeyType, KeyUse, ExportPolicy
from swarmauri_standard.records.provenance import Artifact, VerificationPolicy

private = Ed25519PrivateKey.generate()
key = KeyRef(
    "demo",
    1,
    KeyType.ED25519,
    (KeyUse.SIGN,),
    ExportPolicy.NONE,
    material=private.private_bytes_raw(),
)
artifact = Artifact(b"example", "text/plain", "example.txt")
provider = JwsProvenance()
claims = {"issuer": "Example"}
policy = VerificationPolicy(
    trusted_keys=(private.public_key().public_bytes_raw(),)
)

stored = {}


def store(signed):
    stored["demo"] = signed
    return "demo"


tool = SignContentTool(
    provider=provider,
    artifact=artifact,
    claims=claims,
    resolve_key=lambda: key,
    store=store,
)
result = tool()
assert result["status"] == "signed"
assert asyncio.run(
    provider.verify(
        artifact, evidence=stored[result["reference"]].evidence, policy=policy
    )
).trusted
print(result["status"])
```
<!-- readme-standards:end example.usage -->

### Configuration

Bind resolve_key to a trusted KeyRef supplier. Store both the returned artifact and any detached evidence.

### Error Handling

Handle malformed input at the application boundary. Check verification status before using claims.

### Best Practices

Keep private key material out of logs, metadata and agent prompts.

---

## Package Boundary

### What It Owns

SignContentTool implements the swarmauri.tools entry point. Application code owns persistence and authorization.

### Public API and Import Surfaces

Import `SignContentTool` from `swarmauri_tool_signcontent`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.tools` → `SignContentTool` → `swarmauri_tool_signcontent:SignContentTool`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

Pass a configured provider and artifact at construction.

### Protocol Consumers

Applications using the Swarmauri provenance contract.

### Extensions

Implement IProvenance for another evidence format.

---

## Operations and Readiness

### Operational Requirements

Budget memory for the artifact and any evidence.

### Health and Observability

Record operation outcomes without logging artifact contents.

### Security and Resource Limits

Limit input sizes and use independently configured trust policies.

### Compatibility

Python 3.11 through 3.15 with compatible SDK core and base packages.

---

## Verification

### Tests

Run the package tests with `uv run pytest` in this directory.

### Certification Status

No independent certification is claimed.

### Evidence

See [executable examples](tests/unit/test_readme_sources.py).

---

## FAQ

### Why

The common contract lets applications select an evidence format per workflow.

### How

Run the usage example from the member directory with uv run docs/readme/usage.py.

### When

Verify evidence before relying on issuer claims.

---

## Documentation and Related Packages

### More Documentation

See [usage](docs/readme/usage.py) for the executable example.

### Related Packages

swarmauri_core defines IProvenance and swarmauri_base supplies ProvenanceBase.

### Project Links

<!-- readme-standards:begin project-links -->
- [Documentation](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/40-standards/swarmauri_tool_signcontent#readme)
- [Homepage](https://github.com/swarmauri/swarmauri-sdk)
- [Source](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/40-standards/swarmauri_tool_signcontent)
- [pypi: swarmauri_tool_signcontent](https://pypi.org/project/swarmauri_tool_signcontent/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Follow the [contribution guide](../../../CONTRIBUTING.md).

### Development Setup

Run `uv sync` from this package directory.

### Notes for Maintainers

Keep example sources and their tests in sync.

---

## Governance

### Ownership and Decision Making

Swarmauri SDK maintainers review changes.

### Standards and Policies

Follow the [README policy](../../../tools/readme/POLICY.md).

### Lifecycle and Migration

Planning release. Retain original evidence when migrating providers.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_tool_signcontent/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_tool_signcontent/NOTICE) for attribution.
<!-- readme-standards:end notices -->
