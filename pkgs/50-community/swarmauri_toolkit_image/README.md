# swarmauri_toolkit_image

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_toolkit_image</strong></p>
<p align="center">Compose image generation and enforce the configured signing policy.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_toolkit_image/"><img alt="pypi: swarmauri_toolkit_image unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_toolkit_image%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_image/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_image/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_image/pyproject.toml"><img alt="Layer: community" src="https://img.shields.io/static/v1?label=Layer&amp;message=community&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_image/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_image/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_image/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_toolkit_image/"><img alt="pypi downloads: swarmauri_toolkit_image: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_toolkit_image%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_image/README.md"><img alt="README hits: swarmauri_toolkit_image" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/50-community/swarmauri_toolkit_image/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_image/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_image/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Compose image generation and enforce the configured signing policy.

### Why This Package

This package provides automatic image signing, staged file publication, signing retry for applications using the Swarmauri SDK.

### When to Use

Use this component when an application needs the image workflow described in the usage examples.

### Features

- Automatic image signing.
- Staged file publication.
- Signing retry.

### Non-Goals

Provider accounts, storage credentials, and signing identities are configured by the application.

---

## Getting Started

### Prerequisites

The package supports Python 3.11 through 3.15. Install any application-specific provider or adapter used in your workflow.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_toolkit_image` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

From a Swarmauri SDK checkout, run `uv sync --directory pkgs --package swarmauri_toolkit_image`.

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_toolkit_image` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

From the wheelhouse containing the SDK dependency builds, run `python -m pip install --find-links dist swarmauri_toolkit_image`.

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_toolkit_image` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_toolkit_image
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_image/docs/readme/quick_start.py).

```python
from swarmauri_tool_generateimage import GenerateImageTool
from swarmauri_tool_signimage import ImageSigningConfig, SignImageTool
from swarmauri_toolkit_image import ImageToolkit


def configure(image_model, storage, key_provider, *, scope, key_ref):
    generate = GenerateImageTool(
        model=image_model, storage=storage, scope=scope
    )
    sign = SignImageTool(
        storage=storage,
        scope=scope,
        key_provider=key_provider,
        config=ImageSigningConfig(
            key_ref=key_ref, algorithm="EdDSA", metadata={"issuer": "Studio"}
        ),
    )
    return ImageToolkit(
        generate_tool=generate, sign_tool=sign, signing_policy="always"
    )
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example shows the package’s configuration and workflow entry point.

---

## Usage

### Common Workflows

The configure example takes a byte-returning image model, an SDK storage adapter, and a key provider with an Ed25519 key. For the DeepInfra adapter shown in the generator guide, set output="base64" on GenerateImageTool. Call toolkit.get_tool_by_name("GenerateImageTool")(prompt) to run generation with the policy applied. Pass the returned result to save_first_signed_image. Use retry_signing with the retry batch ID after correcting a signing failure.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_image/docs/readme/usage.py).

```python
from pathlib import Path


def save_first_signed_image(toolkit, result, output: Path):
    if result["status"] != "signed":
        raise RuntimeError(result["status"])
    signature = result["signatures"][0]
    artifact_id = signature["artifact_id"]
    output.write_bytes(toolkit.read_image(artifact_id))
    output.with_suffix(".jws.json").write_bytes(
        toolkit.read_signature(artifact_id, signature["signature_id"])
    )
```
<!-- readme-standards:end example.usage -->

**Expected output.** With a successful signing result and `Path("mug.png")`, the helper writes two files to the working directory.

```text
mug.png
mug.jws.json
```

### Configuration

Use the public constructor or loader shown above. The caller supplies application-specific collaborators when constructing a component.

### Error Handling

Check the structured tool or agent outcome before using image references or reporting that signing succeeded.

### Best Practices

Use a distinct storage scope per authorized session and retrieve images through the toolkit after publication.

---

## Package Boundary

### What It Owns

Compose image generation and enforce the configured signing policy.

### Public API and Import Surfaces

Import `ImageToolkit` from `swarmauri_toolkit_image`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.toolkits` → `ImageToolkit` → `swarmauri_toolkit_image:ImageToolkit`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

Inject the collaborators required by your application through the public constructor.

### Protocol Consumers

Swarmauri applications can use this component through the corresponding SDK resource family.

### Extensions

Supply compatible SDK components through the inputs shown in the examples.

---

## Operations and Readiness

### Operational Requirements

Set up the application collaborators listed above before running the workflow. Use a test provider and isolated scope for local verification.

### Health and Observability

Check tool outcomes, provider health, and storage availability in the application.

### Security and Resource Limits

Set provider and storage limits at the application boundary. Keep signing keys in the configured key provider.

### Compatibility

Python 3.11 through 3.15. Check the Python support of any provider adapter installed alongside this package.

---

## Verification

### Tests

Run the package’s pytest suite from the SDK workspace.

### Certification Status

The package is in planning status. Its tests are available in the repository.

### Evidence

The package tests and maintained example sources are available alongside its manifest.

---

## FAQ

### Why

Compose image generation and enforce the configured signing policy.

### How

Use the installation instructions and the workflow examples in this guide.

### When

Use it when your image workflow needs automatic image signing, staged file publication, signing retry.

---

## Documentation and Related Packages

### More Documentation

See the maintained example sources under `docs/readme`.

### Related Packages

See the SDK package index for the image tools, toolkit, agents, and packaged skills.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_toolkit_image](https://pypi.org/project/swarmauri_toolkit_image/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Follow the SDK contribution guide and keep workflow examples in sync with the public API.

### Development Setup

Use the SDK uv workspace and run the package’s lint and test commands.

### Notes for Maintainers

Keep the package import path and registered component name aligned with the manifest.

---

## Governance

### Ownership and Decision Making

The Swarmauri SDK maintainers review changes to this package.

### Standards and Policies

Follow the SDK contribution and package README policies.

### Lifecycle and Migration

This is a new package in planning status.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_image/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_toolkit_image/NOTICE) for attribution.
<!-- readme-standards:end notices -->
