# swarmauri_skill_image_generation

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_skill_image_generation</strong></p>
<p align="center">Package the Agent Skill for generating images with GenerateImageTool.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_skill_image_generation/"><img alt="pypi: swarmauri_skill_image_generation unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_skill_image_generation%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_image_generation/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_image_generation/pyproject.toml"><img alt="Python: &gt;=3.10,&lt;3.15" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.10%2C%3C3.15&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_image_generation/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_image_generation/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_image_generation/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_image_generation/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_skill_image_generation/"><img alt="pypi downloads: swarmauri_skill_image_generation: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_skill_image_generation%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_image_generation/README.md"><img alt="README hits: swarmauri_skill_image_generation" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_skill_image_generation/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_image_generation/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_image_generation/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Package the Agent Skill for generating images with GenerateImageTool.

### Why This Package

This package provides tool instructions, packaged SKILL.md, prompt preparation for applications using the Swarmauri SDK.

### When to Use

Use this component when an application needs the image workflow described in the usage examples.

### Features

- Tool instructions.
- Packaged SKILL.md.
- Prompt preparation.

### Non-Goals

Provider accounts, storage credentials, and signing identities are configured by the application.

---

## Getting Started

### Prerequisites

The package supports Python 3.10 through 3.14. Install any application-specific provider or adapter used in your workflow.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_skill_image_generation` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

From a Swarmauri SDK checkout, run `uv sync --directory pkgs --package swarmauri_skill_image_generation`.

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_skill_image_generation` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

From the wheelhouse containing the SDK dependency builds, run `python -m pip install --find-links dist swarmauri_skill_image_generation`.

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_skill_image_generation` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_skill_image_generation
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_image_generation/docs/readme/quick_start.py).

```python
from swarmauri_skill_image_generation import ImageGenerationSkill


skill = ImageGenerationSkill.from_default()
print(skill.name)
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example shows the package’s installed skill name.

---

## Usage

### Common Workflows

Load the packaged skill with from_default and supply it to ImageSkillAgent. Its declared tool name is GenerateImageTool.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_image_generation/docs/readme/usage.py).

```python
from swarmauri_skill_image_generation import ImageGenerationSkill


skill = ImageGenerationSkill.from_default()
print(skill.allowed_tools)
print(skill.instructions)
```
<!-- readme-standards:end example.usage -->

**Expected output.** The first line lists the allowed tool. The packaged instructions follow and begin with this sentence.

```text
['GenerateImageTool']
Turn the user's request into a clear image prompt and call GenerateImageTool.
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

Package the Agent Skill for generating images with GenerateImageTool.

### Public API and Import Surfaces

Import `ImageGenerationSkill` from `swarmauri_skill_image_generation`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.skills` → `ImageGenerationSkill` → `swarmauri_skill_image_generation:ImageGenerationSkill`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The installed skill loader reads its bundled instructions and tool declaration.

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

Python 3.10 through 3.14. Check the Python support of any provider adapter installed alongside this package.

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

Package the Agent Skill for generating images with GenerateImageTool.

### How

Use the installation instructions and the workflow examples in this guide.

### When

Use it when your image workflow needs tool instructions, packaged SKILL.md, prompt preparation.

---

## Documentation and Related Packages

### More Documentation

See the maintained example sources under `docs/readme`.

### Related Packages

See the SDK package index for the image tools, toolkit, agents, and packaged skills.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_skill_image_generation](https://pypi.org/project/swarmauri_skill_image_generation/)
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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_image_generation/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_skill_image_generation/NOTICE) for attribution.
<!-- readme-standards:end notices -->
