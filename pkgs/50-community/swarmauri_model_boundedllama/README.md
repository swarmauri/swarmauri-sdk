# swarmauri_model_boundedllama

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_model_boundedllama</strong></p>
<p align="center">Generate text offline from a local Llama checkpoint with bounded greedy decoding.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_model_boundedllama/"><img alt="pypi: swarmauri_model_boundedllama unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_model_boundedllama%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_model_boundedllama/pyproject.toml"><img alt="Source version: 0.1.1" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.1&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_model_boundedllama/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_model_boundedllama/pyproject.toml"><img alt="Layer: community" src="https://img.shields.io/static/v1?label=Layer&amp;message=community&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_model_boundedllama/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_model_boundedllama/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_model_boundedllama/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_model_boundedllama/"><img alt="pypi downloads: swarmauri_model_boundedllama: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_model_boundedllama%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_model_boundedllama/README.md"><img alt="README hits: swarmauri_model_boundedllama" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/50-community/swarmauri_model_boundedllama/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_model_boundedllama/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_model_boundedllama/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Generate text offline from a local Llama checkpoint with bounded greedy decoding.

### Why This Package

Use BoundedLlamaModel to generate text offline from a local Llama checkpoint with bounded greedy decoding.

### When to Use

Use this provider when you need reproducible results from explicit inputs.

### Features

- Generate text offline from a local Llama checkpoint with bounded greedy decoding.
- Use the public import shown below. The examples include complete inputs and expected output.

### Non-Goals

The 600-token input limit includes framing. Generation stops at EOS or after at most 400 output tokens.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. From `pkgs/` install the local inference dependencies with `uv sync --package swarmauri_model_boundedllama --extra local` on a platform supported by PyTorch. Supply a local directory containing `config.json`, `tokenizer.json` and `model.safetensors`.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_model_boundedllama` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_model_boundedllama` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_model_boundedllama` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_model_boundedllama
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_model_boundedllama/docs/readme/quick_start.py).

```python
from pathlib import Path
import sys
from swarmauri_model_boundedllama import BoundedLlamaModel
from swarmauri_core.models.ITextGenerationModel import GenerationRequest

request = GenerationRequest("Write a Python identity function.", max_tokens=64)
if len(sys.argv) == 2:
    model = BoundedLlamaModel(checkpoint=Path(sys.argv[1]))
    result = model.generate(request)
    print(result.text)
else:
    print("Pass a local checkpoint directory")
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

Run `python docs/readme/quick_start.py PATH_TO_CHECKPOINT` to print generated text. Without a checkpoint both scripts print `Pass a local checkpoint directory`.

---

## Usage

### Common Workflows

Run `python docs/readme/usage.py PATH_TO_CHECKPOINT` to print input and output token counts.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_model_boundedllama/docs/readme/usage.py).

```python
from pathlib import Path
import sys
from swarmauri_model_boundedllama import BoundedLlamaModel
from swarmauri_core.models.ITextGenerationModel import GenerationRequest

request = GenerationRequest("Write a Python identity function.", max_tokens=64)
if len(sys.argv) == 2:
    model = BoundedLlamaModel(checkpoint=Path(sys.argv[1]))
    result = model.generate(request)
    print(result.input_tokens, result.output_tokens)
else:
    print("Pass a local checkpoint directory")
```
<!-- readme-standards:end example.usage -->

### Configuration

Use the public import shown below. The examples include complete inputs and expected output.

### Error Handling

Check the model type, tokenizer and token budgets when validation fails.

### Best Practices

Use the same checkpoint and prompt for repeatable comparisons.

---

## Package Boundary

### What It Owns

The provider reads the Llama configuration, prepends the configured beginning-of-sequence token and honors the checkpoint stop tokens.

### Public API and Import Surfaces

Import BoundedLlamaModel from `swarmauri_model_boundedllama`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.models` → `BoundedLlamaModel` → `swarmauri_model_boundedllama:BoundedLlamaModel`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

Supply local weights. No model credentials are needed.

### Protocol Consumers

Use the maintained examples to connect this component to an application.

### Extensions

Prepare a UTF-8 prompt before calling generate.

---

## Operations and Readiness

### Operational Requirements

Evaluate trusted inputs in memory. The examples run offline.

### Health and Observability

Record both token counts with each response.

### Security and Resource Limits

Bound the input size and avoid logging confidential values.

### Compatibility

Use Python 3.11 through 3.15 and the matching workspace contracts.

---

## Verification

### Tests

From `pkgs/`, run `uv run --package swarmauri_model_boundedllama --directory 50-community/swarmauri_model_boundedllama pytest`.

### Certification Status

No external certification is claimed.

### Evidence

[Executable examples](tests/unit/test_readme_sources.py) cover both documented paths.

---

## FAQ

### Why

The BoundedLlamaModel provider can be tested independently of the application using it.

### How

Run both examples with the local swarmauri_model_boundedllama installation and compare their outputs with the documented values.

### When

Check checkpoint provenance before comparing results.

---

## Documentation and Related Packages

### More Documentation

Read the [implementation](swarmauri_model_boundedllama/BoundedLlamaModel.py) for dispatch details.

### Related Packages

The matching `swarmauri_core` and `swarmauri_base` workspace packages provide contracts and component bases.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_model_boundedllama](https://pypi.org/project/swarmauri_model_boundedllama/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Add a unit test for each change in behavior and run both examples.

### Development Setup

From `pkgs/`, run `uv sync --package swarmauri_model_boundedllama`.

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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_model_boundedllama/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_model_boundedllama/NOTICE) for attribution.
<!-- readme-standards:end notices -->
