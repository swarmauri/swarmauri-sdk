# swarmauri_agent_supervisor

<!-- readme-standards:begin branding -->
<p align="center"><a href="https://github.com/swarmauri/swarmauri-sdk"><img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/master/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"></a></p>
<p align="center"><strong>swarmauri_agent_supervisor</strong></p>
<p align="center">Assign task-scoped work to SDK agents and coordinate their results.</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_agent_supervisor/"><img alt="pypi: swarmauri_agent_supervisor unpublished" src="https://img.shields.io/static/v1?label=pypi&amp;message=swarmauri_agent_supervisor%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_supervisor/pyproject.toml"><img alt="Source version: 0.1.0" src="https://img.shields.io/static/v1?label=Source%20version&amp;message=0.1.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_supervisor/pyproject.toml"><img alt="Python: &gt;=3.11,&lt;3.16" src="https://img.shields.io/static/v1?label=Python&amp;message=%3E%3D3.11%2C%3C3.16&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_supervisor/pyproject.toml"><img alt="Layer: standards" src="https://img.shields.io/static/v1?label=Layer&amp;message=standards&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_supervisor/README.md#lifecycle-and-migration"><img alt="Lifecycle: active" src="https://img.shields.io/static/v1?label=Lifecycle&amp;message=active&amp;labelColor=292421&amp;color=24654A"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_supervisor/LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/static/v1?label=License&amp;message=Apache-2.0&amp;labelColor=292421&amp;color=994525"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_supervisor/NOTICE"><img alt="Notice: attribution" src="https://img.shields.io/static/v1?label=Notice&amp;message=attribution&amp;labelColor=292421&amp;color=994525"></a>
</p>
<p align="center">
<a href="https://pypi.org/project/swarmauri_agent_supervisor/"><img alt="pypi downloads: swarmauri_agent_supervisor: unpublished" src="https://img.shields.io/static/v1?label=pypi%20downloads&amp;message=swarmauri_agent_supervisor%3A%20unpublished&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_supervisor/README.md"><img alt="README hits: swarmauri_agent_supervisor" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/40-standards/swarmauri_agent_supervisor/README.md.svg?label=README%20hits&amp;labelColor=292421&amp;color=08704E"></a>
</p>
<p align="center">
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="README standards: CI gate" src="https://img.shields.io/static/v1?label=README%20standards&amp;message=CI%20gate&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_supervisor/tests/unit/test_readme_sources.py"><img alt="Tests: example source" src="https://img.shields.io/static/v1?label=Tests&amp;message=example%20source&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_supervisor/README.md#certification-status"><img alt="Certification: not certified" src="https://img.shields.io/static/v1?label=Certification&amp;message=not%20certified&amp;labelColor=292421&amp;color=805500"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/tools/readme/POLICY.md"><img alt="Governance: repository policy" src="https://img.shields.io/static/v1?label=Governance&amp;message=repository%20policy&amp;labelColor=292421&amp;color=67437E"></a>
<a href="https://github.com/swarmauri/swarmauri-sdk/actions/workflows/readme-standards.yml"><img alt="Evidence: source and CI" src="https://img.shields.io/static/v1?label=Evidence&amp;message=source%20and%20CI&amp;labelColor=292421&amp;color=67437E"></a>
</p>
<p align="center"><a href="#overview">Overview</a> · <a href="#installation">Installation</a> · <a href="#quick-start">Quick Start</a> · <a href="#usage">Usage</a> · <a href="#public-api-and-import-surfaces">API</a> · <a href="#contributing">Contributing</a> · <a href="#governance">Governance</a> · <a href="#license">License</a></p>
<!-- readme-standards:end branding -->

---

## Overview

### Summary

Assign task-scoped work to SDK agents and coordinate their results.

### Why This Package

AgentWorkerDriver sends a structured Assignment to an agent.

### When to Use

Choose `SupervisorAgent` when your host supplies an execution runtime and registered agent worker drivers.

### Features

- Assign task-scoped work to SDK agents and coordinate their results.
- AgentWorkerDriver sends a structured Assignment to an agent.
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
`swarmauri_agent_supervisor` is not declared published. From the source checkout:

```bash
uv pip install .
```
<!-- readme-standards:end installation.uv -->

#### Install with pip

<!-- readme-standards:begin installation.pip -->
`swarmauri_agent_supervisor` is not declared published. From the source checkout:

```bash
python -m pip install .
```
<!-- readme-standards:end installation.pip -->

#### Install with Poetry

<!-- readme-standards:begin installation.poetry -->
`swarmauri_agent_supervisor` is not declared published. From a separate Poetry project, replace the path with your checkout:

```bash
poetry add /path/to/swarmauri_agent_supervisor
```
<!-- readme-standards:end installation.poetry -->

### Quick Start

#### Example

<!-- readme-standards:begin example.quick-start -->
Source: [docs/readme/quick_start.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_supervisor/docs/readme/quick_start.py).

```python
import asyncio
from pathlib import Path
from tempfile import TemporaryDirectory

from swarmauri_agent_execution import WorkBinding
from swarmauri_agent_supervisor import AgentWorkerDriver, SupervisorAgent
from swarmauri_base.agents.AgentBase import AgentBase
from swarmauri_permission_default import Permission
from swarmauri_decisionprovider_rule import RuleDecisionProvider
from swarmauri_execution_default import DefaultExecutionController
from swarmauri_runstore_sqlite import SqliteRunStore
from swarmauri_taskmanager_default import DefaultTaskManager
from swarmauri_taskstore_sqlite import SqliteTaskStore


class InventoryAgent(AgentBase):
    """Return stock from the local warehouse."""

    llm: None = None
    units: int = 8

    async def aexec(self, input_str, llm_kwargs=None):
        print("Inventory worker", input_str.binding, input_str.task_id)
        return {"available": self.units}


class FulfillmentAgent(AgentBase):
    """Prepare a local packing list from the approved upstream stock check."""

    llm: None = None

    async def aexec(self, input_str, llm_kwargs=None):
        stock = input_str.inputs["inventory"]["available"]
        if stock < 3:
            raise ValueError("Not enough inventory")
        print("Packing worker", input_str.binding, input_str.task_id)
        return {"packed": 3, "remaining": stock - 3}


async def main():
    with TemporaryDirectory() as folder:
        drivers = {
            "warehouse": AgentWorkerDriver(worker=InventoryAgent()),
            "packing": AgentWorkerDriver(worker=FulfillmentAgent()),
        }
        bindings = (
            WorkBinding(
                "inventory", "warehouse", Permission("read", "stock", "studio")
            ),
            WorkBinding(
                "fulfill",
                "packing",
                Permission("pack", "order-42", "studio"),
                after=("inventory",),
                approval=False,
            ),
        )
        store = SqliteTaskStore(path=Path(folder) / "tasks.db")
        controller = DefaultExecutionController(
            tasks=store,
            checkpoints=SqliteRunStore(path=Path(folder) / "runs.db"),
            drivers=drivers,
        )
        manager = DefaultTaskManager(store=store, executions=controller)
        agent = SupervisorAgent(
            workers=drivers,
            manager=manager,
            controller=controller,
            store=store,
            subject="operator",
            tenant="studio",
            bindings=bindings,
            provider=RuleDecisionProvider(),
        )
        progress = await agent.aexec("Pack three units for order 42")
        print(progress.results)
        print(progress.status)


if __name__ == "__main__":
    asyncio.run(main())
```
<!-- readme-standards:end example.quick-start -->

#### Expected Result

The first example prints `completed`. The usage example ends with `completed`.

---

## Usage

### Common Workflows

AgentWorkerDriver sends a structured Assignment to an agent. Each worker receives only its declared upstream results. The host controls which drivers can participate. A worker may finish an in-flight call before a pause takes effect.

The example runs locally using temporary SQLite stores and a rule provider. Default answers are scripted. Run these commands in the installed development environment from this package directory.

```powershell
python docs/readme/usage.py --interactive
python docs/readme/usage.py --deny
python docs/readme/usage.py --stock 3
python docs/readme/usage.py --stock 1
```

The supervisor checks inventory first. Eight units select packing, three select reservation and one stops the task before fulfillment. Denying approval leaves the inventory result intact. Bind trusted workers only. An assignment scopes inputs but does not isolate worker code.

<!-- readme-standards:begin example.usage -->
Source: [docs/readme/usage.py](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_supervisor/docs/readme/usage.py).

```python
import argparse
import asyncio
from pathlib import Path
from tempfile import TemporaryDirectory

from swarmauri_agent_execution import WorkBinding
from swarmauri_agent_supervisor import AgentWorkerDriver, SupervisorAgent
from swarmauri_base.agents.AgentBase import AgentBase
from swarmauri_decisionrecords_default import Decision
from swarmauri_permission_default import Permission
from swarmauri_decisionprovider_rule import RuleDecisionProvider
from swarmauri_execution_default import DefaultExecutionController
from swarmauri_runstore_sqlite import SqliteRunStore
from swarmauri_skill_human_interaction import HumanInteractionSkill
from swarmauri_taskmanager_default import DefaultTaskManager
from swarmauri_taskstore_sqlite import SqliteTaskStore


class InventoryAgent(AgentBase):
    """Return stock from the local warehouse."""

    llm: None = None
    units: int = 8

    async def aexec(self, input_str, llm_kwargs=None):
        print("Inventory worker", input_str.binding, input_str.task_id)
        return {"available": self.units}


class FulfillmentAgent(AgentBase):
    """Prepare a local packing list from the approved upstream stock check."""

    llm: None = None

    async def aexec(self, input_str, llm_kwargs=None):
        stock = input_str.inputs["inventory"]["available"]
        if stock < 3:
            raise ValueError("Not enough inventory")
        print("Packing worker", input_str.binding, input_str.task_id)
        return {"packed": 3, "remaining": stock - 3}


class ReserveAgent(AgentBase):
    """Hold the last three items for pickup rather than shipping them."""

    llm: None = None

    async def aexec(self, input_str, llm_kwargs=None):
        stock = input_str.inputs["inventory"]["available"]
        if stock != 3:
            raise ValueError("Expected the last three units")
        print("Reservation worker", input_str.task_id)
        return {"held": 3, "remaining": 0}


def policy(view):
    if dict(view.states)["inventory"] == "completed":
        import json

        stock = json.loads(dict(view.results)["inventory"])["available"]
        if stock < 3:
            return Decision("stop")
        if dict(view.states)["fulfill"] == "new":
            driver = "reserve" if stock == 3 else "packing"
            return Decision("start", "fulfill", driver=driver)
    return None


async def main(interactive=False, deny=False, stock=8):
    with TemporaryDirectory() as folder:
        drivers = {
            "warehouse": AgentWorkerDriver(worker=InventoryAgent(units=stock)),
            "packing": AgentWorkerDriver(worker=FulfillmentAgent()),
            "reserve": AgentWorkerDriver(worker=ReserveAgent()),
        }
        bindings = (
            WorkBinding(
                "inventory", "warehouse", Permission("read", "stock", "studio")
            ),
            WorkBinding(
                "fulfill",
                "packing",
                Permission("pack", "order-42", "studio"),
                after=("inventory",),
                approval=True,
                alternatives=("reserve",),
            ),
        )
        store = SqliteTaskStore(path=Path(folder) / "tasks.db")
        controller = DefaultExecutionController(
            tasks=store,
            checkpoints=SqliteRunStore(path=Path(folder) / "runs.db"),
            drivers=drivers,
        )
        manager = DefaultTaskManager(store=store, executions=controller)
        agent = SupervisorAgent(
            workers=drivers,
            manager=manager,
            controller=controller,
            store=store,
            subject="operator",
            tenant="studio",
            bindings=bindings,
            skills=(HumanInteractionSkill.from_default(),),
            provider=RuleDecisionProvider(rules=(policy,)),
        )
        task_id = agent.submit("Fulfill order 42 for three units")
        print("Task", task_id)
        progress = await agent.run(task_id)
        while progress.pending:
            pending = progress.pending
            question = pending.decision
            print(question.action, question.question)
            if question.action == "clarify":
                answer = input("Channel > ") if interactive else "beta"
            else:
                answer = (
                    input("Approve? [yes/no] > ").strip().lower() == "yes"
                    if interactive
                    else not (deny and question.action == "approve")
                )
            agent.respond(task_id, pending.interaction_id, answer)

            progress = await agent.run(task_id)
        for choice in progress.history:
            print("Decision", choice.action, choice.target, choice.driver)
        print("Results", progress.results)
        print(progress.status)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--interactive", action="store_true")
    parser.add_argument("--deny", action="store_true")
    parser.add_argument("--stock", type=int, default=8)
    asyncio.run(main(**vars(parser.parse_args())))
```
<!-- readme-standards:end example.usage -->

### Configuration

Configure `SupervisorAgent` using an execution runtime and registered agent worker drivers. Keep authority in the host application.

### Error Handling

Inspect the execution status and pending interaction. Reject outdated responses and review any failed step before repeating external effects.

### Best Practices

Keep credentials outside prompts and use host-defined operation limits.

---

## Package Boundary

### What It Owns

Assign task-scoped work to SDK agents and coordinate their results.

### Public API and Import Surfaces

Import `SupervisorAgent`, `AgentWorkerDriver`, `Assignment` from `swarmauri_agent_supervisor`.

### Entry Points

<!-- readme-standards:begin entry-points -->
- `swarmauri.agents` → `SupervisorAgent` → `swarmauri_agent_supervisor:SupervisorAgent`
<!-- readme-standards:end entry-points -->

### Injected Dependencies

The host provides an execution runtime and registered agent worker drivers. Install the workspace example dependencies with the dev group.

### Protocol Consumers

Use the maintained examples to connect this component to an application.

### Extensions

Keep an execution runtime and registered agent worker drivers separate from model-supplied arguments.

---

## Operations and Readiness

### Operational Requirements

Use a single host event loop and a consistent task store, manager and controller. Keep the agent instance alive across user responses. The driver checkpoints persist in the configured store. Pending questions, assignments and decision history are local to the process. A pause is cooperative.

### Health and Observability

Track decisions by task ID. Keep document contents and credentials out of logs.

### Security and Resource Limits

The host authenticates the actor and authorizes task access before dispatch. Limit payload size and runtime in the host.

### Compatibility

Use Python 3.11 through 3.15 and the matching workspace contracts.

---

## Verification

### Tests

From `pkgs/`, run `uv run --package swarmauri_agent_supervisor --directory 40-standards/swarmauri_agent_supervisor pytest`.

### Certification Status

No external certification is claimed.

### Evidence

[Executable examples](tests/unit/test_readme_sources.py) cover both documented paths.

---

## FAQ

### Why

Assign task-scoped work to SDK agents and coordinate their results.

### How

Call `submit(objective)`, then await `run(task_id)` or `advance(task_id)`. Inspect the returned progress before responding to a pending interaction.

### When

Use direct construction when the application knows its execution strategy.

---

## Documentation and Related Packages

### More Documentation

Read the [implementation](swarmauri_agent_supervisor/SupervisorAgent.py) for dispatch details.

### Related Packages

The matching `swarmauri_core` and `swarmauri_base` workspace packages provide contracts and component bases.

### Project Links

<!-- readme-standards:begin project-links -->
- [Repository](https://github.com/swarmauri/swarmauri-sdk)
- [pypi: swarmauri_agent_supervisor](https://pypi.org/project/swarmauri_agent_supervisor/)
<!-- readme-standards:end project-links -->

---

## Contributing

### How to Contribute

Add a unit test for each change in behavior and run both examples.

### Development Setup

From `pkgs/`, run `uv sync --package swarmauri_agent_supervisor`.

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
Licensed under `Apache-2.0`. See [LICENSE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_supervisor/LICENSE).
<!-- readme-standards:end license -->

### Notices

<!-- readme-standards:begin notices -->
See [NOTICE](https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/40-standards/swarmauri_agent_supervisor/NOTICE) for attribution.
<!-- readme-standards:end notices -->
