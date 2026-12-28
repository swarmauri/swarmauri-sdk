# Migrating execution and workflow records

Use `swarmauri_core` for annotations and the family modules in `swarmauri_base` for direct construction. Behavioral components such as execution drivers and run stores retain their registered bases. Shared values have no component identity or plugin discovery.

| Core family | Constructor module | Records |
|---|---|---|
| `decisions` | `swarmauri_base.decisions` | `Decision`, `DecisionObservation`, `PendingInteraction` |
| `executions` | `swarmauri_base.executions` | `ExecutionCapabilities`, `ExecutionSnapshot`, `DriverStep` |
| `intents` | `swarmauri_base.intents` | `Intent` |
| `invocations` | `swarmauri_base.invocations` | `InvocationContext`, `EdgeAuthorizationBinding`, `InvocationRequest`, `InvocationResult` |
| `run_stores` | `swarmauri_base.run_stores` | `RunCheckpoint` |
| `workflows` | `swarmauri_base.workflows` | `NodeDefinition`, `EdgeDefinition`, `GraphDefinition`, `ServiceBinding` |

The old `swarmauri_core.decisions.Observation` is now `DecisionObservation`. Use `IDecisionObservation` for the contract. This distinguishes a view of allowed actions from an evaluation observation. The former concrete core imports have been removed.

## Updating a snapshot

```python
from swarmauri_core.executions import IExecutionSnapshot
from swarmauri_base.executions import ExecutionSnapshot

snapshot: IExecutionSnapshot = ExecutionSnapshot("run", "task", "local")
paused = snapshot.revised(status="paused")
assert snapshot.status == "ready"
assert ExecutionSnapshot(**paused.to_payload()) == paused
```

Replace `dataclasses.replace(record, ...)` with `record.revised(...)` for validated changes. Records are frozen at the field level. Avoid mutating nested dictionaries. Use `to_payload()` in place of `dataclasses.asdict()` for domain data. Component metadata is excluded. The `execution.v1` checkpoint format and invocation JSON keys stay the same. Use the invocation codec for strict envelope and correlation checks.

Custom `BoundInvokerBase` adapters must set `result_type` to the invocation result implementation and declare the concrete edge field when accepting dictionaries. Run stores use the checkpoint contract to advance revisions.
