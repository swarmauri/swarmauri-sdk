# swarmauri_invoker_tool

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_invoker_tool</strong></p>
<p align="center">Execute a bound SDK tool through its asynchronous policy-aware executor.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_invoker_tool/"><img alt="pypi: swarmauri_invoker_tool unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_invoker_tool%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_tool/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_tool/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_tool/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_tool/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_tool/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_tool/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_invoker_tool/"><img alt="pypi downloads: swarmauri_invoker_tool: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_invoker_tool%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_tool/README.md"><img alt="README hits: swarmauri_invoker_tool" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_invoker_tool/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_tool/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_tool/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Execute a bound SDK tool through its asynchronous policy-aware executor.

### Why This Package

Preserve call IDs, approval decisions and structured failures.

### When to Use

Choose `ToolInvoker` when your host supplies tool and optional executor.

### Features

- Preserve call IDs, approval decisions and structured failures.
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
`swarmauri_invoker_tool` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_invoker_tool` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_invoker_tool` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_invoker_tool
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_tool/docs/readme/quick_start.py).

```python
"""Run the tool invocation example locally."""

import asyncio

from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_core.invocations import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
)
from swarmauri_core.permissions import Permission
from swarmauri_invoker_tool import ToolInvoker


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

    class ReadBrief(ToolBase):
        name: str = "read_brief"

        def __call__(self, resource):
            return {"brief": "Winter issue"}[resource]

    invoker = ToolInvoker(edge=edge, tool=ReadBrief())
    result = await invoker.invoke(request, context)
    print(result.value.status, result.value.value)


if __name__ == "__main__":
    asyncio.run(main())
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints `completed Winter issue`. The usage example also prints `failed`.

---

## Usage

### Common Workflows

The result retains the executor status, error and value. Check `status` before consuming the value, including when composing workflows.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_tool/docs/readme/usage.py).

```python
"""Run the tool invocation example locally."""

import asyncio
from dataclasses import replace

from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_core.invocations import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
)
from swarmauri_core.permissions import Permission
from swarmauri_invoker_tool import ToolInvoker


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

    class ReadBrief(ToolBase):
        name: str = "read_brief"

        def __call__(self, resource):
            return {"brief": "Winter issue"}[resource]

    invoker = ToolInvoker(edge=edge, tool=ReadBrief())
    result = await invoker.invoke(request, context)
    print(result.value.status, result.value.value)

    failed = await invoker.invoke(
        replace(
            request,
            invocation_id="call-2",
            arguments={"resource": "brief", "unexpected": True},
        ),
        context,
    )
    print(failed.value.status)


if __name__ == "__main__":
    asyncio.run(main())
```
<!-- readme-standards:end example.usage -->

### Configuration

Construct `ToolInvoker` with tool and optional executor. Set `delegated=False` on a local edge. The caller, task, operation, permission and resource must match.

### Error Handling

Handle permission errors before retrying. The result retains the executor status, error and value. Check `status` before consuming the value, including when composing workflows.

### Best Practices

Keep context in host code. Assign a fresh invocation ID to each distinct operation.

---

## Package Boundary

### What It Owns

Execute a bound SDK tool through its asynchronous policy-aware executor.

### Public API and Import Surfaces

Import `ToolInvoker` from `swarmauri_invoker_tool`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.invocations` → `ToolInvoker` → `swarmauri_invoker_tool:ToolInvoker`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The host provides tool and optional executor. The examples use local collaborators.

### Protocol Consumers

Applications and agents can accept `IInvoker` and await `invoke(request, context)`.

### Extensions

Keep tool and optional executor separate from model-supplied arguments.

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

From `pkgs/`, run `uv run --package swarmauri_invoker_tool --directory 40-standards/swarmauri_invoker_tool pytest`.

### Certification Status

No external certification is claimed.

### Evidence

[Executable examples](tests/unit/test_readme_sources.py) cover both documented paths.

---

## FAQ

### Why

Preserve call IDs, approval decisions and structured failures.

### How

Inject tool and optional executor and await the configured invoker.

### When

Use direct construction when the application knows its execution strategy.

---

## Documentation and Related Packages

### More Documentation

Read the [implementation](swarmauri_invoker_tool/ToolInvoker.py) for dispatch details.

### Related Packages

See `swarmauri_core.invocations` for envelopes and `swarmauri_base.invocations` for component bases.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_invoker_tool](https://pypi.org/project/swarmauri_invoker_tool/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Add a unit test for each change in behavior and run both examples.

### Development Setup

From `pkgs/`, run `uv sync --package swarmauri_invoker_tool`.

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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_tool/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_tool/NOTICE) for attribution.
<!-- readme-standards:end notices -->
