# swarmauri_utils_image

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_utils_image</strong></p>
<p align="center">Convert images between Pillow objects, local files, Base64 and HTTP URLs.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_utils_image/"><img alt="pypi: swarmauri_utils_image unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_utils_image%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_utils_image/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_utils_image/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_utils_image/pyproject.toml"><img alt="Layer: swarmauri_standard" src="https://img.shields.io/static/v1?label=Layer&amp;message=swarmauri_standard&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_utils_image/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_utils_image/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_utils_image/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_utils_image/"><img alt="pypi downloads: swarmauri_utils_image: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_utils_image%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_utils_image/README.md"><img alt="README hits: swarmauri_utils_image" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/30-standard-kernel/swarmauri_utils_image/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_utils_image/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_utils_image/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Convert images between local paths, Base64 text, HTTP URLs and Pillow objects on Python 3.11–3.15.

### Why This Package

Image conversion requires Pillow and HTTP support. Install this small package to use those functions independently of the SDK facade.

### When to Use

Use it to prepare an image payload, decode a response or save an image locally.

### Features

- Encode a Pillow image as Base64 PNG.
- Load a local file into memory.
- Fetch an image from a trusted URL and save it to a file.

### Non-Goals

This package does not run inference or manage persistent storage.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. The local examples require no network credentials.

### Installation

Install the package with your preferred Python packaging tool:
```bash
uv pip install .
```

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_utils_image` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_utils_image` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_utils_image` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_utils_image
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_utils_image/docs/readme/quick_start.py).

```python
from PIL import Image
from swarmauri_utils_image.in_memory_img_to_base64 import (
    in_memory_img_to_base64,
)

image = Image.new("RGB", (2, 2), "red")
encoded = in_memory_img_to_base64(image)
print(encoded[:8])
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example demonstrates the documented `swarmauri_utils_image` source boundary or workflow. Complete its required configuration first. README CI checks the maintained source’s syntax and declarations; it does not claim that external services or the application workflow were exercised.

---

## Usage

### Common Workflows

Use the following example to verify image dimensions after a Base64 round trip.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_utils_image/docs/readme/usage.py).

```python
from PIL import Image
from swarmauri_utils_image.in_memory_img_to_base64 import (
    in_memory_img_to_base64,
)

from swarmauri_utils_image.base64_to_in_memory_img import (
    base64_to_in_memory_img,
)

image = Image.new("RGB", (2, 2), "red")
encoded = in_memory_img_to_base64(image)

with base64_to_in_memory_img(encoded) as decoded:
    assert decoded.size == (2, 2)
    print(decoded.size)
```
<!-- readme-standards:end example.usage -->

### Configuration

Choose the conversion by its input and output types. Pass paths, images and credentials directly to the appropriate function.

### Error Handling

Handle file I/O errors, invalid image data and HTTP failures at the application boundary.

### Best Practices

Use trusted inputs and limit download sizes before decoding images.

---

## Package Boundary

### What It Owns

This package owns twelve conversions among four image representations.

### Public API and Import Surfaces

Import each function from the module with the same name, for example `from swarmauri_utils_image.file_path_to_base64 import file_path_to_base64`.

### Entry Points

These functions use ordinary Python imports and require no plugin entry points.

<!-- readme-standards:begin entry-points -->
This package declares no command-line, GUI, or plugin entry points in its manifest.
<!-- readme-standards:end entry-points -->

### Injected Dependencies

Callers supply file paths, image objects or encoded text. For image hosting use `swarmauri_storage_imgbb.ImgBBStorage`.

### Protocol Consumers

Applications use the returned PNG data, Pillow images and file paths directly.

### Extensions

Wrap a converter in application code to apply custom validation.

---

## Operations and Readiness

### Operational Requirements

Local conversions require enough memory for the decoded pixels. URL conversions require network access.

### Health and Observability

Check output dimensions and content type at the call site.

### Security and Resource Limits

Restrict outbound URLs and output paths. Keep private image payloads out of logs.

### Compatibility

Python 3.11 through 3.15 are supported. Standard retains the legacy image module paths.

---

## Verification

### Tests

Run `uv run --package swarmauri_utils_image pytest` from the package directory.

### Certification Status

No independent certification is claimed.

### Evidence

The unit tests check pixel equality, file conversion and mocked HTTP responses.

---

## FAQ

### Why

PNG encoding preserves pixel values across a local round trip.

### How

Use the example above to decode Base64 into a Pillow image and close it after use.

### When

Use local conversions when data must stay on the host.

---

## Documentation and Related Packages

### More Documentation

See the runnable examples in `docs/readme/`.

### Related Packages

The legacy import paths remain available in `swarmauri_standard.utils`.

### Project Links

<!-- readme-standards:begin project-links -->
- [pypi: swarmauri_utils_image](https://pypi.org/project/swarmauri_utils_image/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

If you want to contribute to swarmauri-sdk, read up on our [guidelines for contributing](https://github.com/swarmauri/swarmauri-sdk/blob/master/contributing.md) that will help you get started.

### Development Setup

Install uv and run the unit tests from this package directory.

### Notes for Maintainers

Edit authored prose directly in this `swarmauri_utils_image` README. Update source examples in `docs/readme/`, then run `readme-standards render --root . --write` from the package directory and review the diff. Required headings and generated blocks come from package-guide-v1.

---

## Governance

### Ownership and Decision Making

Changes to `swarmauri_utils_image` follow the maintainer review process of [swarmauri/swarmauri-sdk](https://github.com/swarmauri/swarmauri-sdk) and its contribution guide. Author attribution remains in the [manifest](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_utils_image/pyproject.toml); this README does not assign new publishing or administrative authority.

### Standards and Policies

`swarmauri_utils_image` follows the versioned [package-guide-v1 outline](https://github.com/groupsum/readme-standards/blob/master/docs/outline.md). All fixed headings, hierarchy, order, separators, and package-specific branding are checked by CI; reviewers assess the accuracy and usefulness of authored claims.

### Lifecycle and Migration

The `swarmauri_utils_image` source version is `0.1.0`.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_utils_image/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/30-standard-kernel/swarmauri_utils_image/NOTICE) for attribution.
<!-- readme-standards:end notices -->
