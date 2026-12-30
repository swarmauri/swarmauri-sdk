# swarmauri_watermark_hybrid

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_watermark_hybrid</strong></p>
<p align="center">Embed variable-length image identifiers with adaptive DWT-DCT quantization and verify signed provenance.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_watermark_hybrid/"><img alt="pypi: swarmauri_watermark_hybrid unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_watermark_hybrid%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_hybrid/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_hybrid/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_hybrid/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_hybrid/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_hybrid/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_hybrid/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_watermark_hybrid/"><img alt="pypi downloads: swarmauri_watermark_hybrid: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_watermark_hybrid%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_hybrid/README.md"><img alt="README hits: swarmauri_watermark_hybrid" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_watermark_hybrid/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_hybrid/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_hybrid/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Embed variable-length image identifiers with adaptive DWT-DCT quantization and verify signed provenance.

### Why This Package

HybridWatermark uses adaptive DWT-DCT quantization with the shared DwtDctWatermarkBase. It runs locally with NumPy and SciPy.

### When to Use

Use a registry ID to reconnect a copy with its source after metadata loss.

### Features

- Embed variable-length image identifiers with adaptive DWT-DCT quantization and verify signed provenance.
- Blind extraction uses repeated votes, Reed–Solomon correction and CRC-32.
- Geometry search covers grid shifts, rotations, flips, selected display scales and small projective distortions.
- Detached Ed25519 signatures bind a recovered ID to RGB pixels.

### Non-Goals

A recovered identifier alone cannot authenticate the image or establish ownership.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. For this unreleased package, use the workspace checkout with its matching base package. Run the examples from the package directory with the development dependencies installed.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_watermark_hybrid` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_watermark_hybrid` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_watermark_hybrid` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_watermark_hybrid
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_hybrid/docs/readme/quick_start.py).

```python
from swarmauri_watermark_hybrid import HybridWatermark

print(HybridWatermark().resource)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints `Watermark`.

---

## Usage

### Common Workflows

The second example uses an ephemeral demonstration key and prints `True` for a verified round trip.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_hybrid/docs/readme/usage.py).

```python
from PIL import Image
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from swarmauri_watermark_hybrid import (
    HybridWatermark,
    embed_signed,
    verify_signed,
)

codec = HybridWatermark(payload_bytes=8, parity_bytes=8)
key = Ed25519PrivateKey.generate()
image = Image.new("RGB", (512, 512), "gray")
marked, record = embed_signed(
    codec, image, b"asset001", issuer="demo", key=key
)
print(
    verify_signed(codec, marked, record, issuer="demo", key=key.public_key())
)
```
<!-- readme-standards:end example.usage -->

### Configuration

Supply a Pillow RGB image and exactly `payload_bytes` bytes (1–16, default 6). Choose `parity_bytes=4` or `8` for correction of up to two or four erroneous byte symbols per codeword. Use the same provider, length, parity and `strength` (0.5–1.5, default 1.0) for extraction. Larger payloads can affect fidelity.

Adaptive strength is enabled by default. Set `adaptive=False` to disable texture weighting. Set `geometry=False` for native-grid extraction only. The decoder tries the original frame first. It can then compensate for blur, reduce the influence of unstable coefficients and retry Reed–Solomon decoding with two or four low-confidence byte erasures. After failed registration, bounded Gaussian deconvolution retries the native and 80% display grids. Every recovered modern frame must satisfy its CRC. The decoder does not need the original image or transform parameters.

The additional search applies from 144 pixels on the shorter side through 4,194,304 pixels of area. It uses dark border wedges to estimate small rotations and tests selected angles on dark corners. It probes display scales including 80%, 90% and two thirds. At 224 pixels and above it also probes horizontal and vertical perspective coefficients from ±0.02 through ±0.06. It cannot undo arbitrary camera framing, UI overlays or combined edits. Clean images and misses can take substantially longer than aligned detections. Benchmark results for simulated screenshots describe resampling only. See the [full extension](../../../tools/watermarks/FULL.md). Hybrid now rejects legacy six-byte CRC-16 frames by default. Use `HybridWatermark(legacy_crc16=True)` only when migrating old marks. This also permits legacy checks on restored grids and increases false positives. The flag never changes newly embedded frames.

`embed_signed` returns a marked image and a detached JSON record. Keep the record in your own registry. Supply the trusted public key and expected issuer to `verify_signed`. Metadata changes that preserve RGB pixels can verify. A lossy export may preserve the ID while invalidating the signature. This SDK-specific record does not implement C2PA.

### Error Handling

Check the image mode and payload length on ValueError. Treat None as an unsuccessful extraction.

### Best Practices

Verify extraction after export and retain the unmodified source. Never trust a recovered ID alone.

---

## Package Boundary

### What It Owns

The provider owns pixel encoding and blind extraction. Applications manage identifier allocation, key custody and storage.

### Public API and Import Surfaces

Import HybridWatermark, embed_signed and verify_signed from `swarmauri_watermark_hybrid`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.watermarks` → `HybridWatermark` → `swarmauri_watermark_hybrid:HybridWatermark`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

Provide a unique binary asset ID from your registry. Signing requires an Ed25519 private key from the cryptography package.

### Protocol Consumers

Use the maintained examples to connect this component to an application.

### Extensions

Sign the final file after embedding and retain the original separately.

---

## Operations and Readiness

### Operational Requirements

Use RGB images at least 128 pixels on each side. The codec runs offline. Off-center cropping can break synchronization.

### Health and Observability

Check extraction against the issued ID after final encoding.

### Security and Resource Limits

Bound the input size and avoid logging confidential values.

### Compatibility

Use Python 3.11 through 3.15 and the matching workspace contracts.

---

## Verification

### Tests

From `pkgs/`, run `uv run --package swarmauri_watermark_hybrid --directory 40-standards/swarmauri_watermark_hybrid pytest`.

### Certification Status

No external certification is claimed.

### Evidence

[Executable examples](tests/unit/test_readme_sources.py) cover both documented paths.

---

## FAQ

### Why

The payload travels in pixel values, so a metadata-only edit can preserve it.

### How

Run both examples with the local swarmauri_watermark_hybrid installation and compare their outputs with the documented values.

### When

Choose a reference population before evaluating changes.

---

## Documentation and Related Packages

### More Documentation

Read the [implementation](swarmauri_watermark_hybrid/HybridWatermark.py) for dispatch details.

### Related Packages

The matching `swarmauri_core` and `swarmauri_base` workspace packages provide contracts and component bases.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_watermark_hybrid](https://pypi.org/project/swarmauri_watermark_hybrid/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Add a unit test for each change in behavior and run both examples.

### Development Setup

From `pkgs/`, run `uv sync --package swarmauri_watermark_hybrid`.

### Notes for Maintainers

Update the Python sources under `docs/readme` before rendering the guide.

---

## Governance

### Ownership and Decision Making

Swarmauri SDK maintainers review changes to the public component contract.

### Standards and Policies

Follow the [package README policy](../../../tools/readme/POLICY.md).

### Lifecycle and Migration

Version 0.1.0 is under development. Use the local checkout before publication.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_hybrid/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_hybrid/NOTICE) for attribution.
<!-- readme-standards:end notices -->
