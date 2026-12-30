# swarmauri_watermark_visible

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_watermark_visible</strong></p>
<p align="center">Apply translucent tiled and corner text or logo watermarks to RGB and RGBA images.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_watermark_visible/"><img alt="pypi: swarmauri_watermark_visible unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_watermark_visible%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_visible/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_visible/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_visible/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_visible/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_visible/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_visible/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_watermark_visible/"><img alt="pypi downloads: swarmauri_watermark_visible: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_watermark_visible%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_visible/README.md"><img alt="README hits: swarmauri_watermark_visible" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_watermark_visible/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_visible/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_visible/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Apply translucent tiled and corner text or logo watermarks to RGB and RGBA images.

### Why This Package

A repeating pattern keeps a label visible across the frame. A single corner mark reserves more space for the image.

### When to Use

Use this renderer for preview labels, proof sheets, credited photographs and branded exports.

### Features

- Render a single corner, a staggered translucent background or both.
- Supply text or a Pillow image with an alpha channel for either placement.
- Configure color, outline, opacity, size, margin, tile spacing and angle.

### Non-Goals

Visible labels can be cropped or edited. This renderer provides no authentication or blind payload recovery.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. For this unreleased package, use the workspace checkout with its matching base package. Run the examples from the package directory with the development dependencies installed.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_watermark_visible` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_watermark_visible` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_watermark_visible` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_watermark_visible
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_visible/docs/readme/quick_start.py).

```python
from swarmauri_watermark_visible import VisibleWatermark

print(VisibleWatermark().resource)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints `Watermark`.

---

## Usage

### Common Workflows

The second example prints `True` after adding a repeated preview label and a separate credit. Save the returned image with `marked.save("preview.png")`.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_visible/docs/readme/usage.py).

```python
from PIL import Image
from swarmauri_watermark_visible import VisibleWatermark

image = Image.new("RGB", (640, 480), "gray")
renderer = VisibleWatermark(
    mode="both",
    background_opacity=0.18,
    corner="bottom_right",
    corner_opacity=0.85,
)
marked = renderer.apply(image, "PREVIEW", corner_mark="Swarmauri")
print(marked.tobytes() != image.tobytes())
```
<!-- readme-standards:end example.usage -->

### Configuration

Use `mode="background"` for an angled tile pattern over the entire frame, `"corner"` for a single mark (default), or `"both"`. The background is an overlay across the whole image. It does not segment the subject. Choose `top_left`, `top_right`, `bottom_left` or `bottom_right` (default).

Set `background_opacity` (0.18) and `corner_opacity` (0.85) from zero to one. These multiply any logo alpha. The `background_size` (0.30) and `corner_size` (0.25) set the longest side of each mark as a fraction of the shorter image side. The same unit applies to `margin` (0.04) and `spacing` (0.12). Only tiles rotate with `angle` (30 degrees).

For text, use `color` and `outline` with Pillow color names. The built-in font has limited glyph coverage. To use a custom design, pass a Pillow RGBA logo directly. In both mode the same mark is applied twice unless you pass a different `corner_mark`.

### Error Handling

Supply a nonempty RGB or RGBA image and printable text up to 128 characters, or an image logo. UTF-8 decoding errors surface through embed.

### Best Practices

Check the result at delivery size against both light and dark content.

---

## Package Boundary

### What It Owns

The renderer composites the mark on a copy and leaves the caller responsible for encoding and metadata.

### Public API and Import Surfaces

Import `VisibleWatermark` from `swarmauri_watermark_visible`. Use `apply(image, mark)` with text or an image, or `embed(image, payload)` for UTF-8 bytes.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.watermarks` → `VisibleWatermark` → `swarmauri_watermark_visible:VisibleWatermark`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The caller supplies all image and logo pixels in memory.

### Protocol Consumers

Use the maintained examples to connect this component to an application.

### Extensions

Apply the visible layer before embedding an invisible identifier or signing the final output.

---

## Operations and Readiness

### Operational Requirements

Rendering runs offline with Pillow. The source and mark must fit in memory.

### Health and Observability

Measure changed pixel coverage and compare matched exports with swarmauri_measurement_watermark.

### Security and Resource Limits

Bound the input size and avoid logging confidential values.

### Compatibility

Use Python 3.11 through 3.15 and the matching workspace contracts.

---

## Verification

### Tests

From `pkgs/`, run `uv run --package swarmauri_watermark_visible --directory 40-standards/swarmauri_watermark_visible pytest`.

### Certification Status

No external certification is claimed.

### Evidence

[Executable examples](tests/unit/test_readme_sources.py) cover both documented paths.

---

## FAQ

### Why

A translucent pattern and a prominent credit serve different purposes. Combined mode provides both in one call.

### How

Run both examples with the local swarmauri_watermark_visible installation and compare their outputs with the documented values.

### When

Use a corner for a discreet credit or add tiling when an image may be cropped.

---

## Documentation and Related Packages

### More Documentation

Read the [implementation](swarmauri_watermark_visible/VisibleWatermark.py) for dispatch details.

### Related Packages

The matching `swarmauri_core` and `swarmauri_base` workspace packages provide contracts and component bases.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_watermark_visible](https://pypi.org/project/swarmauri_watermark_visible/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Add a unit test for each change in behavior and run both examples.

### Development Setup

From `pkgs/`, run `uv sync --package swarmauri_watermark_visible`.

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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_visible/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_watermark_visible/NOTICE) for attribution.
<!-- readme-standards:end notices -->
