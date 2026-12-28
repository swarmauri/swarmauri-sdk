# swarmauri_decisionprovider_composite

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_decisionprovider_composite</strong></p>
<p align="center">Consult decision providers in priority order until one proposes an action.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_decisionprovider_composite/"><img alt="pypi: swarmauri_decisionprovider_composite unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_decisionprovider_composite%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_decisionprovider_composite/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_decisionprovider_composite/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_decisionprovider_composite/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_decisionprovider_composite/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_decisionprovider_composite/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_decisionprovider_composite/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_decisionprovider_composite/"><img alt="pypi downloads: swarmauri_decisionprovider_composite: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_decisionprovider_composite%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_decisionprovider_composite/README.md"><img alt="README hits: swarmauri_decisionprovider_composite" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_decisionprovider_composite/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_decisionprovider_composite/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_decisionprovider_composite/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Consult decision providers in priority order until one proposes an action.

### Why This Package

Only explicit abstention selects the next provider.

### When to Use

Choose `CompositeDecisionProvider` when your host supplies ordered decision providers.

### Features

- Consult decision providers in priority order until one proposes an action.
- Only explicit abstention selects the next provider.
- Load the package through its public Python import.

### Non-Goals

The caller owns identity verification, retries and durable deduplication.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. For this unreleased package, use the workspace checkout with its matching base package. Run the examples from the package directory with the development dependencies installed.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_decisionprovider_composite` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_decisionprovider_composite` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_decisionprovider_composite` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_decisionprovider_composite
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_decisionprovider_composite/docs/readme/quick_start.py).

```python
import asyncio

from swarmauri_decisionrecords_default import Decision, DecisionObservation
from swarmauri_decisionprovider_composite import CompositeDecisionProvider
from swarmauri_decisionprovider_rule import RuleDecisionProvider


async def main():
    view = DecisionObservation(
        "review",
        "Prepare a brief",
        (("draft", "new"),),
        (Decision("start", "draft"), Decision("wait")),
    )
    first = RuleDecisionProvider(fallback=False)
    provider = CompositeDecisionProvider(
        providers=(first, RuleDecisionProvider())
    )
    print((await provider.decide(view)).action)


if __name__ == "__main__":
    asyncio.run(main())
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The first example prints `start`. The usage example ends with `wait`.

---

## Usage

### Common Workflows

Only explicit abstention selects the next provider. Errors propagate. Place mandatory policy checks in the host even when using rule-based providers.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_decisionprovider_composite/docs/readme/usage.py).

```python
import asyncio

from swarmauri_decisionrecords_default import Decision, DecisionObservation
from swarmauri_decisionprovider_composite import CompositeDecisionProvider
from swarmauri_decisionprovider_rule import RuleDecisionProvider


async def main():
    view = DecisionObservation(
        "review",
        "Prepare a brief",
        (("draft", "new"),),
        (Decision("start", "draft"), Decision("wait")),
    )
    first = RuleDecisionProvider(
        fallback=False, rules=(lambda view: Decision("wait"),)
    )
    provider = CompositeDecisionProvider(
        providers=(first, RuleDecisionProvider())
    )
    print((await provider.decide(view)).action)


if __name__ == "__main__":
    asyncio.run(main())
```
<!-- readme-standards:end example.usage -->

### Configuration

Configure `CompositeDecisionProvider` using ordered decision providers. Keep authority in the host application.

### Error Handling

Reject malformed decisions and surface provider errors to the host. A provider exception must not silently authorize an action.

### Best Practices

Keep credentials outside prompts and use host-defined operation limits.

---

## Package Boundary

### What It Owns

Consult decision providers in priority order until one proposes an action.

### Public API and Import Surfaces

Import `CompositeDecisionProvider` from `swarmauri_decisionprovider_composite`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.decision_providers` → `CompositeDecisionProvider` → `swarmauri_decisionprovider_composite:CompositeDecisionProvider`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The host provides ordered decision providers. Install the workspace example dependencies with the dev group.

### Protocol Consumers

Use the maintained examples to connect this component to an application.

### Extensions

Keep ordered decision providers separate from model-supplied arguments.

---

## Operations and Readiness

### Operational Requirements

Run inside an asyncio event loop. The examples start their own loop.

### Health and Observability

Track decisions by task ID. Keep document contents and credentials out of logs.

### Security and Resource Limits

The host authenticates the actor and authorizes task access before dispatch. Limit payload size and runtime in the host.

### Compatibility

Use Python 3.11 through 3.15 and the matching workspace contracts.

---

## Verification

### Tests

From `pkgs/`, run `uv run --package swarmauri_decisionprovider_composite --directory 40-standards/swarmauri_decisionprovider_composite pytest`.

### Certification Status

No external certification is claimed.

### Evidence

[Executable examples](tests/unit/test_readme_sources.py) cover both documented paths.

---

## FAQ

### Why

Consult decision providers in priority order until one proposes an action.

### How

Await `provider.decide(observation)`. An explicit None means the provider abstains.

### When

Use direct construction when the application knows its execution strategy.

---

## Documentation and Related Packages

### More Documentation

Read the [implementation](swarmauri_decisionprovider_composite/CompositeDecisionProvider.py) for dispatch details.

### Related Packages

The matching `swarmauri_core` and `swarmauri_base` workspace packages provide contracts and component bases.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_decisionprovider_composite](https://pypi.org/project/swarmauri_decisionprovider_composite/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Add a unit test for each change in behavior and run both examples.

### Development Setup

From `pkgs/`, run `uv sync --package swarmauri_decisionprovider_composite`.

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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_decisionprovider_composite/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_decisionprovider_composite/NOTICE) for attribution.
<!-- readme-standards:end notices -->
