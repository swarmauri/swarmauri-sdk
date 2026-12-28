# swarmauri_storage_imgbb

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_storage_imgbb</strong></p>
<p align="center">Upload base64 data, image files or Pillow images to ImgBB through an injectable HTTP client.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_storage_imgbb/"><img alt="pypi: swarmauri_storage_imgbb unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_storage_imgbb%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_imgbb/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_imgbb/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_imgbb/pyproject.toml"><img alt="Layer: community" src="https://img.shields.io/static/v1?label=Layer&amp;message=community&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_imgbb/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_imgbb/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_imgbb/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_storage_imgbb/"><img alt="pypi downloads: swarmauri_storage_imgbb: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_storage_imgbb%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_imgbb/README.md"><img alt="README hits: swarmauri_storage_imgbb" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/50-community/swarmauri_storage_imgbb/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_imgbb/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_imgbb/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Upload base64 data, image files or Pillow images to ImgBB through an injectable HTTP client.

### Why This Package

Upload bytes with `upload`, a path with `upload_file`, raw base64 with `upload_base64` or a Pillow image with `upload_image`.

### When to Use

Use `ImgBBStorage` when the application needs this behavior independently of a workflow.

### Features

- Upload base64 data, image files or Pillow images to ImgBB through an injectable HTTP client.
- Supply a private API key and an image you intend to share with ImgBB.

### Non-Goals

ImgBB assigns the URL. This component provides no keyed lookup, directory transfer or deletion.

---

## Getting Started

### Prerequisites

Python 3.11 through 3.15 and the SDK dependencies listed in pyproject.toml.

### Installation

Install from the workspace checkout while this package is unpublished.

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_storage_imgbb` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_storage_imgbb` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_storage_imgbb` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_storage_imgbb
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

Confirm the public import before configuring the application.

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_imgbb/docs/readme/quick_start.py).

```python
from swarmauri_storage_imgbb import ImgBBStorage

print(ImgBBStorage.__name__)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The script prints `ImgBBStorage`.

---

## Usage

### Common Workflows

Supply a private API key and an image you intend to share with ImgBB.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_imgbb/docs/readme/usage.py).

```python
from swarmauri_storage_imgbb import ImgBBStorage


def upload(path, api_key, client):
    storage = ImgBBStorage(api_key=api_key, client=client)
    return storage.upload_file(path, expiration=600).url
```
<!-- readme-standards:end example.usage -->

### Configuration

Pass an API key and optionally an httpx.Client. The optional expiration is a lifetime of 60 to 15552000 seconds. The public ImageUpload receipt contains url, provider_id and the requested expiration_seconds. Keep the original bytes in a keyed store if needed.

### Error Handling

Propagate errors to the caller. Before retrying an operation, check whether the receiving service already completed it.

### Best Practices

Keep authenticated context outside model input. Avoid logging raw messages or bearer tokens.

---

## Package Boundary

### What It Owns

The adapter encodes image bytes, submits a form and checks the ImgBB response.

### Public API and Import Surfaces

Import `ImgBBStorage` from `swarmauri_storage_imgbb`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.image_storage` → `ImgBBStorage` → `swarmauri_storage_imgbb:ImgBBStorage`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The caller owns the injected httpx.Client. Omit it to use the default HTTP transport.

### Protocol Consumers

Applications and agent workflows can use this package directly.

### Extensions

Supply alternate implementations of the injected dependencies when testing.

---

## Operations and Readiness

### Operational Requirements

Uploads send the image and API key to ImgBB over HTTPS.

### Health and Observability

Record outcomes and durations without logging credential material.

### Security and Resource Limits

Bound requests and restrict access to configured destinations. Use authenticated transports across process boundaries.

### Compatibility

Supported Python versions range from 3.11 through 3.15.

---

## Verification

### Tests

Run `uv run --package swarmauri_storage_imgbb pytest` from the member directory. The live integration test uploads the bundled test image to ImgBB for ten minutes only when both `RUN_IMGBB_LIVE=1` and `IMGBB_API_KEY` are set.

### Certification Status

No independent certification has been issued.

### Evidence

The unit tests in `tests/unit` exercise package behavior and the maintained examples.

---

## FAQ

### Why

The image storage interface fits hosts that assign their own identifiers. Use a keyed adapter for original files, metadata and signatures.

### How

Supply a private API key and an image you intend to share with ImgBB.

### When

Use the quick start to check imports before attempting a live deployment.

---

## Documentation and Related Packages

### More Documentation

See the runnable source under `docs/readme` and the [ImgBB upload API](https://api.imgbb.com/).

### Related Packages

`httpx` and `Pillow`.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_storage_imgbb](https://pypi.org/project/swarmauri_storage_imgbb/)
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

The former utility package has been retired. Replace its base64, file and Pillow helpers with the corresponding upload methods and read `.url` on the receipt.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_imgbb/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_imgbb/NOTICE) for attribution.
<!-- readme-standards:end notices -->
