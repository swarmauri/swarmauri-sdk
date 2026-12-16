# swarmauri_invoker_workflow

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_invoker_workflow</strong></p>
<p align="center">Compose ordered invokers with explicit request mapping between steps.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_invoker_workflow/"><img alt="pypi: swarmauri_invoker_workflow unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_invoker_workflow%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_workflow/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_workflow/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_workflow/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_workflow/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_workflow/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_workflow/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_invoker_workflow/"><img alt="pypi downloads: swarmauri_invoker_workflow: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_invoker_workflow%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_workflow/README.md"><img alt="README hits: swarmauri_invoker_workflow" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_invoker_workflow/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_workflow/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_workflow/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Compose ordered invokers with explicit request mapping between steps.

### Why This Package

Chain independently bound operations under the same host context.

### When to Use

Choose `WorkflowInvoker` when your host supplies ordered WorkflowStep instances.

### Features

- Chain independently bound operations under the same host context.
- Return an `InvocationResult` with the original invocation ID.
- Use the SDK invocation contract from Python without a plugin manager.

### Non-Goals

The caller owns identity verification, retries and durable deduplication.

---

## Getting Started

### Prerequisites

Use Python 3.11 through 3.15. For this unreleased package, use the workspace checkout with its matching base package. Run the examples from the package directory with the development dependencies installed.

### Installation

#### Install with uv

<!-- readme-standards:begin installation.uv -->
`swarmauri_invoker_workflow` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_invoker_workflow` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_invoker_workflow` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_invoker_workflow
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_workflow/docs/readme/quick_start.py).

```python
"""Run the workflow invocation example locally."""

import asyncio
from dataclasses import replace

from swarmauri_core.invocations import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
)
from swarmauri_core.permissions import Permission
from swarmauri_invoker_direct import DirectInvoker
from swarmauri_invoker_workflow import WorkflowInvoker, WorkflowStep


async def main():
    permission = Permission("documents:read", "brief", "studio")
    edge = EdgeAuthorizationBinding(
        "read-brief",
        "editor",
        "documents",
        "read",
        (permission,),
        delegated=False,
    )
    context = InvocationContext("editor", "review")
    request = InvocationRequest(
        "call-1",
        edge.edge_id,
        context.task_id,
        "read",
        permission,
        {"resource": "brief"},
    )

    read = DirectInvoker(
        edge=edge, handler=lambda resource: {"brief": "Winter issue"}[resource]
    )
    format_title = DirectInvoker(
        edge=edge, handler=lambda resource, title: title.upper()
    )
    invoker = WorkflowInvoker(
        edge=edge,
        steps=(
            WorkflowStep(read, lambda req, prev: req),
            WorkflowStep(
                format_title,
                lambda req, prev: replace(
                    req, arguments={**req.arguments, "title": prev}
                ),
            ),
        ),
    )
    result = await invoker.invoke(request, context)
    print(result.value)


if __name__ == "__main__":
    asyncio.run(main())
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints `WINTER ISSUE`. The usage example also prints `call-2`.

---

## Usage

### Common Workflows

Each step receives the outer request and previous value. Step IDs are stable for the same invocation ID and position. Keep the plan stable across retries. Exceptions stop the sequence. Check structured tool failures in the mapper.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_workflow/docs/readme/usage.py).

```python
"""Run the workflow invocation example locally."""

import asyncio
from dataclasses import replace

from swarmauri_core.invocations import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
)
from swarmauri_core.permissions import Permission
from swarmauri_invoker_direct import DirectInvoker
from swarmauri_invoker_workflow import WorkflowInvoker, WorkflowStep


async def main():
    permission = Permission("documents:read", "brief", "studio")
    edge = EdgeAuthorizationBinding(
        "read-brief",
        "editor",
        "documents",
        "read",
        (permission,),
        delegated=False,
    )
    context = InvocationContext("editor", "review")
    request = InvocationRequest(
        "call-1",
        edge.edge_id,
        context.task_id,
        "read",
        permission,
        {"resource": "brief"},
    )

    read = DirectInvoker(
        edge=edge, handler=lambda resource: {"brief": "Winter issue"}[resource]
    )
    format_title = DirectInvoker(
        edge=edge, handler=lambda resource, title: title.upper()
    )
    invoker = WorkflowInvoker(
        edge=edge,
        steps=(
            WorkflowStep(read, lambda req, prev: req),
            WorkflowStep(
                format_title,
                lambda req, prev: replace(
                    req, arguments={**req.arguments, "title": prev}
                ),
            ),
        ),
    )
    result = await invoker.invoke(request, context)
    print(result.value)

    next_result = await invoker.invoke(
        replace(request, invocation_id="call-2"), context
    )
    print(next_result.invocation_id)


if __name__ == "__main__":
    asyncio.run(main())
```
<!-- readme-standards:end example.usage -->

### Configuration

Construct `WorkflowInvoker` with ordered WorkflowStep instances. Set `delegated=False` on a local edge. The caller, task, operation, permission and resource must match.

### Error Handling

Handle permission errors before retrying. Each step receives the outer request and previous value. Step IDs are stable for the same invocation ID and position. Keep the plan stable across retries. Exceptions stop the sequence. Check structured tool failures in the mapper.

### Best Practices

Keep context in host code. Assign a fresh invocation ID to each distinct operation.

---

## Package Boundary

### What It Owns

Compose ordered invokers with explicit request mapping between steps.

### Public API and Import Surfaces

Import `WorkflowInvoker`, `WorkflowStep` from `swarmauri_invoker_workflow`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.invocations` → `WorkflowInvoker` → `swarmauri_invoker_workflow:WorkflowInvoker`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The host provides ordered WorkflowStep instances. Install the workspace example dependencies with the dev group.

### Protocol Consumers

Applications and agents can accept `IInvoker` and await `invoke(request, context)`.

### Extensions

Keep ordered WorkflowStep instances separate from model-supplied arguments.

---

## Operations and Readiness

### Operational Requirements

Run inside an asyncio event loop. The examples start their own loop.

### Health and Observability

Correlate results by invocation ID. Keep document contents and credentials out of logs.

### Security and Resource Limits

The host authenticates the actor and authorizes task access before dispatch. Limit payload size and runtime in the host.

### Compatibility

Supports Python 3.11 through 3.15 and the SDK invocation envelopes.

---

## Verification

### Tests

From `pkgs/`, run `uv run --package swarmauri_invoker_workflow --directory 40-standards/swarmauri_invoker_workflow pytest`.

### Certification Status

No external certification is claimed.

### Evidence

[Executable examples](tests/unit/test_readme_sources.py) cover both documented paths.

---

## FAQ

### Why

Chain independently bound operations under the same host context.

### How

Inject ordered WorkflowStep instances and await the configured invoker.

### When

Use direct construction when the application knows its execution strategy.

---

## Documentation and Related Packages

### More Documentation

Read the [implementation](swarmauri_invoker_workflow/WorkflowInvoker.py) for dispatch details.

### Related Packages

See `swarmauri_core.invocations` for envelopes and `swarmauri_base.invocations` for component bases.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_invoker_workflow](https://pypi.org/project/swarmauri_invoker_workflow/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Add a unit test for each change in behavior and run both examples.

### Development Setup

From `pkgs/`, run `uv sync --package swarmauri_invoker_workflow`.

### Notes for Maintainers

Update the Python sources under `docs/readme` before rendering the guide.

---

## Governance

### Ownership and Decision Making

Swarmauri SDK maintainers review changes to the public invocation contract.

### Standards and Policies

Follow the [package README policy](../../../tools/readme/POLICY.md).

### Lifecycle and Migration

Version 0.1.0 is under development. Use the local checkout before publication.

---

## License and Attribution

### License

<!-- readme-standards:begin license -->
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_workflow/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_workflow/NOTICE) for attribution.
<!-- readme-standards:end notices -->
