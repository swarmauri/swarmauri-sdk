# swarmauri_invoker_task

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_invoker_task</strong></p>
<p align="center">Start a checkpointed execution under an existing task and named driver.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_invoker_task/"><img alt="pypi: swarmauri_invoker_task unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_invoker_task%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_task/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_task/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_task/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_task/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_task/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_task/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_invoker_task/"><img alt="pypi downloads: swarmauri_invoker_task: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_invoker_task%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_task/README.md"><img alt="README hits: swarmauri_invoker_task" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_invoker_task/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_task/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_task/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Start a checkpointed execution under an existing task and named driver.

### Why This Package

Return control to the caller before the first driver step.

### When to Use

Choose `TaskInvoker` when your host supplies execution controller and driver name.

### Features

- Return control to the caller before the first driver step.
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
`swarmauri_invoker_task` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_invoker_task` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_invoker_task` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_invoker_task
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_task/docs/readme/quick_start.py).

```python
"""Run the task invocation example locally."""

import asyncio
from pathlib import Path
from tempfile import TemporaryDirectory
from time import time

from swarmauri_base.executions import ExecutionDriverBase
from swarmauri_executionrecords_default import (
    DriverStep,
    ExecutionCapabilities,
)
from swarmauri_invocationrecords_default import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
)
from swarmauri_permission_default import Permission
from swarmauri_taskrecord_default import TaskRecord
from swarmauri_execution_default import DefaultExecutionController
from swarmauri_invoker_task import TaskInvoker
from swarmauri_runstore_sqlite import SqliteRunStore
from swarmauri_taskstore_sqlite import SqliteTaskStore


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

    class Reader(ExecutionDriverBase):
        def supports(self):
            return ExecutionCapabilities()

        async def step(self, snapshot):
            resource = snapshot.state["arguments"]["resource"]
            return DriverStep(
                {}, completed=True, result={"brief": "Winter issue"}[resource]
            )

    with TemporaryDirectory() as directory:
        tasks = SqliteTaskStore(path=Path(directory) / "tasks.db")
        tasks.create(
            TaskRecord(
                "review", "editor", "studio", (permission,), int(time()) + 60
            )
        )
        controller = DefaultExecutionController(
            tasks=tasks,
            checkpoints=SqliteRunStore(path=Path(directory) / "runs.db"),
            drivers={"reader": Reader()},
        )
        invoker = TaskInvoker(
            edge=edge, controller=controller, driver="reader"
        )
        result = await invoker.invoke(request, context)
        snapshot = result.value
        final = await controller.advance(snapshot.execution_id)
        print(snapshot.status, final.status, final.result)


if __name__ == "__main__":
    asyncio.run(main())
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints `ready completed Winter issue`. The usage example also prints `completed`.

---

## Usage

### Common Workflows

The returned snapshot identifies the execution. Drive it with the controller's advance, pause, resume and stop methods. The host must admit the task and check its permissions. Repeated submissions create new executions.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_task/docs/readme/usage.py).

```python
"""Run the task invocation example locally."""

import asyncio
from pathlib import Path
from tempfile import TemporaryDirectory
from time import time

from swarmauri_base.executions import ExecutionDriverBase
from swarmauri_executionrecords_default import (
    DriverStep,
    ExecutionCapabilities,
)
from swarmauri_invocationrecords_default import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
)
from swarmauri_permission_default import Permission
from swarmauri_taskrecord_default import TaskRecord
from swarmauri_execution_default import DefaultExecutionController
from swarmauri_invoker_task import TaskInvoker
from swarmauri_runstore_sqlite import SqliteRunStore
from swarmauri_taskstore_sqlite import SqliteTaskStore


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

    class Reader(ExecutionDriverBase):
        def supports(self):
            return ExecutionCapabilities()

        async def step(self, snapshot):
            resource = snapshot.state["arguments"]["resource"]
            return DriverStep(
                {}, completed=True, result={"brief": "Winter issue"}[resource]
            )

    with TemporaryDirectory() as directory:
        tasks = SqliteTaskStore(path=Path(directory) / "tasks.db")
        tasks.create(
            TaskRecord(
                "review", "editor", "studio", (permission,), int(time()) + 60
            )
        )
        controller = DefaultExecutionController(
            tasks=tasks,
            checkpoints=SqliteRunStore(path=Path(directory) / "runs.db"),
            drivers={"reader": Reader()},
        )
        invoker = TaskInvoker(
            edge=edge, controller=controller, driver="reader"
        )
        result = await invoker.invoke(request, context)
        snapshot = result.value
        final = await controller.advance(snapshot.execution_id)
        print(snapshot.status, final.status, final.result)
        print(controller.get(snapshot.execution_id).status)


if __name__ == "__main__":
    asyncio.run(main())
```
<!-- readme-standards:end example.usage -->

### Configuration

Construct `TaskInvoker` with execution controller and driver name. Set `delegated=False` on a local edge. The caller, task, operation, permission and resource must match.

### Error Handling

Handle permission errors before retrying. The returned snapshot identifies the execution. Drive it with the controller's advance, pause, resume and stop methods. The host must admit the task and check its permissions. Repeated submissions create new executions.

### Best Practices

Keep context in host code. Assign a fresh invocation ID to each distinct operation.

---

## Package Boundary

### What It Owns

Start a checkpointed execution under an existing task and named driver.

### Public API and Import Surfaces

Import `TaskInvoker` from `swarmauri_invoker_task`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.invocations` → `TaskInvoker` → `swarmauri_invoker_task:TaskInvoker`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The host provides execution controller and driver name. Install the workspace example dependencies with the dev group.

### Protocol Consumers

Applications and agents can accept `IInvoker` and await `invoke(request, context)`.

### Extensions

Keep execution controller and driver name separate from model-supplied arguments.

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

From `pkgs/`, run `uv run --package swarmauri_invoker_task --directory 40-standards/swarmauri_invoker_task pytest`.

### Certification Status

No external certification is claimed.

### Evidence

[Executable examples](tests/unit/test_readme_sources.py) cover both documented paths.

---

## FAQ

### Why

Return control to the caller before the first driver step.

### How

Inject execution controller and driver name and await the configured invoker.

### When

Use direct construction when the application knows its execution strategy.

---

## Documentation and Related Packages

### More Documentation

Read the [implementation](swarmauri_invoker_task/TaskInvoker.py) for dispatch details.

### Related Packages

See `swarmauri_invocationrecords_default` for envelopes and `swarmauri_base.invocations` for component bases.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_invoker_task](https://pypi.org/project/swarmauri_invoker_task/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Add a unit test for each change in behavior and run both examples.

### Development Setup

From `pkgs/`, run `uv sync --package swarmauri_invoker_task`.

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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_task/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_task/NOTICE) for attribution.
<!-- readme-standards:end notices -->
