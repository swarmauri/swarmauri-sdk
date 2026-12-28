# swarmauri_invoker_session

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_invoker_session</strong></p>
<p align="center">Serialize turns on a persistent realtime agent bound to one task.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_invoker_session/"><img alt="pypi: swarmauri_invoker_session unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_invoker_session%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_session/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_session/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_session/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_session/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_session/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_session/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_invoker_session/"><img alt="pypi downloads: swarmauri_invoker_session: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_invoker_session%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_session/README.md"><img alt="README hits: swarmauri_invoker_session" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_invoker_session/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_session/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_session/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Serialize turns on a persistent realtime agent bound to one task.

### Why This Package

Preserve conversation state and prevent interleaved turns.

### When to Use

Choose `SessionInvoker` when your host supplies task identifier and realtime session.

### Features

- Preserve conversation state and prevent interleaved turns.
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
`swarmauri_invoker_session` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_invoker_session` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_invoker_session` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_invoker_session
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_session/docs/readme/quick_start.py).

```python
"""Run the session invocation example locally."""

import asyncio

from swarmauri_invocationrecords_default import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
)
from swarmauri_permission_default import Permission
from swarmauri_invoker_session import SessionInvoker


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
        {"resource": "brief", "input": "summary"},
    )

    class LocalSession:
        def __init__(self):
            self.turns = 0

        async def arun(self, input_data):
            self.turns += 1
            return f"{self.turns} {input_data}"

        async def aclose(self):
            self.turns = 0

    invoker = SessionInvoker(
        edge=edge, session=LocalSession(), task_id=context.task_id
    )
    try:
        result = await invoker.invoke(request, context)
        print(result.value)
    finally:
        await invoker.aclose()


if __name__ == "__main__":
    asyncio.run(main())
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The example prints `1 summary`. The usage example also prints `2 more`.

---

## Usage

### Common Workflows

Pass a connected agent or compatible session. Send the turn in the input argument. One adapter owns one session. Await aclose when finished and discard interrupted sessions.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_session/docs/readme/usage.py).

```python
"""Run the session invocation example locally."""

from pydantic import Field
from swarmauri_livecapabilities_default import LiveCapabilities
import asyncio

from swarmauri_agent_realtime import RealtimeAgent
from swarmauri_base.live_models.events.TextDeltaEvent import TextDeltaEvent
from swarmauri_base.live_models.events.TurnCompleteEvent import (
    TurnCompleteEvent,
)
from swarmauri_base.live_models.LiveModelBase import LiveModelBase
from swarmauri_invocationrecords_default import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
)
from swarmauri_permission_default import Permission
from swarmauri_invoker_session import SessionInvoker


class LocalStream:
    """Emit two local events per turn without contacting a provider."""

    def __init__(self):
        self.turn = 0

    async def asend(self, data):
        self.turn += 1
        self.reply = f"{self.turn} {data}"

    async def astream(self):
        yield TextDeltaEvent(payload=self.reply)
        yield TurnCompleteEvent()

    async def aclose(self):
        self.turn = 0


class LocalModel(LiveModelBase):
    capabilities: LiveCapabilities = Field(default_factory=LiveCapabilities)

    async def aconnect(self, config):
        return LocalStream()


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
        {"resource": "brief", "input": "summary"},
    )

    agent = RealtimeAgent(live_model=LocalModel())
    invoker = SessionInvoker(edge=edge, session=agent, task_id=context.task_id)
    try:
        result = await invoker.invoke(request, context)
        print(result.value.turn.output_text)
        followup = request.revised(
            invocation_id="call-2",
            arguments={"resource": "brief", "input": "more"},
        )
        result = await invoker.invoke(followup, context)
        print(result.value.turn.output_text)
    finally:
        await invoker.aclose()


if __name__ == "__main__":
    asyncio.run(main())
```
<!-- readme-standards:end example.usage -->

### Configuration

Construct `SessionInvoker` with task identifier and realtime session. Set `delegated=False` on a local edge. The caller, task, operation, permission and resource must match.

### Error Handling

Handle permission errors before retrying. Pass a connected agent or compatible session. Send the turn in the input argument. One adapter owns one session. Await aclose when finished and discard interrupted sessions.

### Best Practices

Keep context in host code. Assign a fresh invocation ID to each distinct operation.

---

## Package Boundary

### What It Owns

Serialize turns on a persistent realtime agent bound to one task.

### Public API and Import Surfaces

Import `SessionInvoker`, `TurnSession` from `swarmauri_invoker_session`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.invocations` → `SessionInvoker` → `swarmauri_invoker_session:SessionInvoker`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The host provides task identifier and realtime session. The examples use local collaborators.

### Protocol Consumers

Applications and agents can accept `IInvoker` and await `invoke(request, context)`.

### Extensions

Keep task identifier and realtime session separate from model-supplied arguments.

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

From `pkgs/`, run `uv run --package swarmauri_invoker_session --directory 40-standards/swarmauri_invoker_session pytest`.

### Certification Status

No external certification is claimed.

### Evidence

[Executable examples](tests/unit/test_readme_sources.py) cover both documented paths.

---

## FAQ

### Why

Preserve conversation state and prevent interleaved turns.

### How

Inject task identifier and realtime session and await the configured invoker.

### When

Use direct construction when the application knows its execution strategy.

---

## Documentation and Related Packages

### More Documentation

Read the [implementation](swarmauri_invoker_session/SessionInvoker.py) for dispatch details.

### Related Packages

See `swarmauri_invocationrecords_default` for envelopes and `swarmauri_base.invocations` for component bases.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_invoker_session](https://pypi.org/project/swarmauri_invoker_session/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Add a unit test for each change in behavior and run both examples.

### Development Setup

From `pkgs/`, run `uv sync --package swarmauri_invoker_session`.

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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_session/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_invoker_session/NOTICE) for attribution.
<!-- readme-standards:end notices -->
