# swarmauri_storage_floo

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_storage_floo</strong></p>
<p align="center">Floo managed file storage adapter for SwarmauriSDK</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_storage_floo/"><img alt="pypi: swarmauri_storage_floo unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_storage_floo%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_floo/pyproject.toml"><img alt="Source version: 0.11.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.11.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_floo/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_floo/pyproject.toml"><img alt="Layer: community" src="https://img.shields.io/static/v1?label=Layer&amp;message=community&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_floo/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_floo/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_floo/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_storage_floo/"><img alt="pypi downloads: swarmauri_storage_floo: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_storage_floo%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_floo/README.md"><img alt="README hits: swarmauri_storage_floo" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/50-community/swarmauri_storage_floo/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_floo/tests/unit/test_floo_storage_adapter.py"><img alt="Tests: example tests" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20tests&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_floo/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Use `FlooStorageAdapter` to read and write objects in a private bucket provisioned by Floo for each app environment.

### Why This Package

The adapter reads the credentials Floo injects at deployment and configures S3 checksums automatically. The same code can use separate development and production buckets.

### When to Use

Choose this adapter for a Floo managed storage service. For an independently configured S3 endpoint, use `swarmauri_storage_s3` directly.

### Features

- Reads the injected `STORAGE_*` variables, including the suffixed form for
  named services (`STORAGE_BUCKET_FILES` for `[managed.files]`).
- Reuses the generic S3 adapter (`swarmauri_storage_s3`) for upload,
  download, directory sync, prefix listing, byte and range access.
- Applies the `when_required` checksum settings Floo's S3 interface needs
  (boto3/botocore >= 1.36).
- `floo://bucket/prefix` root URIs and `from_env()` / `from_uri()`
  constructors. `ensure_bucket()` verifies the provisioned bucket .
- Discoverable `swarmauri.storage_adapters` and
  `peagen.plugins.storage_adapters` entry points.

### Non-Goals

Floo provisions buckets when you deploy. The adapter neither creates nor deletes buckets.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. Add the following service to `floo.app.toml` and deploy the app before running either example.

```toml
[managed.files]
type = "storage"
```

### Installation

From the SDK checkout, choose one of the following installation methods.

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_storage_floo` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_storage_floo` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_storage_floo` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_storage_floo
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_floo/docs/readme/quick_start.py).

```python
from swarmauri_storage_floo import FlooStorageAdapter

adapter = FlooStorageAdapter.from_env("files")
print(adapter.root_uri)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints `floo://<bucket>/` for the `files` service. Reading `root_uri` alone does not contact the bucket.

---

## Usage

### Common Workflows

Upload a JSON result under the `runs` prefix, then download it using the same relative key. The example prints the object URI and JSON content.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_floo/docs/readme/usage.py).

```python
from io import BytesIO

from swarmauri_storage_floo import FlooStorageAdapter

adapter = FlooStorageAdapter.from_env("files", prefix="runs")
key = "latest/result.json"
uri = adapter.upload(key, BytesIO(b'{"status":"ok"}'))
print(uri)
print(adapter.download(key).read().decode("utf-8"))
```
<!-- readme-standards:end example.usage -->

### Configuration

Use an HTTPS endpoint with a trusted certificate. For a private CA, pass
`verify="/path/to/ca.pem"` to the constructor. Plain HTTP, embedded
credentials and disabled certificate checks are rejected before connecting.

For `[managed.files]`, Floo supplies `STORAGE_BUCKET_FILES`, `STORAGE_S3_ACCESS_KEY_ID_FILES`, `STORAGE_S3_SECRET_ACCESS_KEY_FILES`, `STORAGE_S3_ENDPOINT_FILES` and `STORAGE_S3_REGION_FILES`. For the default service, call `from_env()` with unsuffixed variables such as `STORAGE_BUCKET`.

You can also pass `bucket`, `access_key` and `secret_key` explicitly or call `FlooStorageAdapter.from_uri("floo://bucket/prefix?service=files")` to combine a bucket and prefix with injected credentials.

### Error Handling

Missing settings raise `ValueError` with the expected variable names. If `await adapter.ensure_bucket()` raises `FileNotFoundError`, check the service declaration and deployment. Check permissions separately for access errors.

### Best Practices

Use a distinct prefix per run when you need to retain previous results. The example replaces the object at `runs/latest/result.json` on subsequent uploads.

---

## Package Boundary

### What It Owns

The adapter maps service names to environment variables, sets checksum defaults, formats `floo://` URIs and checks bucket existence.

### Public API and Import Surfaces

Import `FlooStorageAdapter` from `swarmauri_storage_floo`. Construct it directly or use `from_env()` or `from_uri()`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `peagen.plugins.storage_adapters` → `floo` → `swarmauri_storage_floo.floo_storage_adapter:FlooStorageAdapter`
- `swarmauri.storage_adapters` → `FlooStorageAdapter` → `swarmauri_storage_floo.floo_storage_adapter:FlooStorageAdapter`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

Floo provides the bucket and credentials. The underlying S3 adapter creates a boto3 client with the supplied endpoint and region.

### Protocol Consumers

Callers can use the Swarmauri storage interface to upload a binary stream, download a file or iterate over keys under a prefix.

### Extensions

Use `config_kwargs` for additional botocore settings. Keep request and response checksums set to `when_required` for Floo.

---

## Operations and Readiness

### Operational Requirements

Run the examples inside the deployed app with network access to the storage endpoint. The usage example requires write and read access.

### Health and Observability

Call `await adapter.ensure_bucket()` to check bucket access with `HeadBucket`. This check leaves bucket contents unchanged.

### Security and Resource Limits

Keep service credentials out of source files and logs. `download()` buffers the object in memory, so use range reads for large objects.

### Compatibility

Use boto3 and botocore 1.36 or later for the checksum options. The manifest constrains the Swarmauri base and S3 packages to the 0.11 series.

---

## Verification

### Tests

Run `python -m pytest -m unit` from the package directory. The tests exercise both README examples with an in-memory client, including the printed URI and downloaded JSON.

### Certification Status

This adapter has no external certification.

### Evidence

The [unit tests](tests/unit/test_floo_storage_adapter.py) cover configuration, object operations and bucket checks. They use a fake client. Verify live credentials and permissions in your deployed environment.

---

## FAQ

### Why

**Why does the adapter use a service name?** Floo can provision several buckets for one app. The service name selects the matching credential set.

### How

**How do I select the default bucket?** Call `FlooStorageAdapter.from_env()` without a service name.

### When

**When should I check the bucket?** Use `ensure_bucket()` at startup if the app needs storage before it can accept work.

---

## Documentation and Related Packages

### More Documentation

See the [Floo storage guide](https://getfloo.com/docs/guides/cloud-storage) for service configuration and deployment.

### Related Packages

[swarmauri_storage_s3](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/40-standards/swarmauri_storage_s3) supplies the object operations. [swarmauri_base](https://github.com/swarmauri/swarmauri-sdk/tree/master/pkgs/20-bases/swarmauri_base) defines the adapter base class.

### Project Links

<!-- readme-standards:begin project-links -->
- [pypi: swarmauri_storage_floo](https://pypi.org/project/swarmauri_storage_floo/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Follow the [contribution guide](https://github.com/swarmauri/swarmauri-sdk/blob/master/CONTRIBUTING.md) and include a focused example or regression for changes to `swarmauri_storage_floo`. Keep package behavior, its documented boundary, and its tests aligned.

### Development Setup

From `pkgs/`, run `uv run --package swarmauri_storage_floo --directory 50-community/swarmauri_storage_floo pytest`. Use Python 3.11 or later for README validation.

### Notes for Maintainers

Edit authored prose directly in this `swarmauri_storage_floo` README. Update source examples in `docs/readme/`, then run `readme-standards render --root . --write` from the package directory and review the diff. Required headings and generated blocks come from package-guide-v1.

---

## Governance

### Ownership and Decision Making

SDK maintainers review adapter changes through the [contribution process](https://github.com/swarmauri/swarmauri-sdk/blob/master/CONTRIBUTING.md). Floo manages the storage service.

### Standards and Policies

The [SDK README policy](https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md) defines the required package-guide-v1 structure.

### Lifecycle and Migration

This community adapter is in the planning stage. When moving from a generic S3 client, check the service name, prefix and resulting `floo://` URIs before switching callers.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_floo/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_floo/NOTICE) for attribution.
<!-- readme-standards:end notices -->
