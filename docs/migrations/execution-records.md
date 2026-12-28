# Migrating execution and workflow records

Import contracts from `swarmauri_core.<family>` and reusable bases from `swarmauri_base.<family>`. Each base inherits its interface first and `ComponentBase` second. Each default implementation inherits only its matching base. Declare the concrete distribution in each project that constructs records.

| Core family | Concrete package | Records |
|---|---|---|
| `decisions` | `swarmauri_decisionrecords_default` | `Decision`, `DecisionObservation`, `PendingInteraction` |
| `executions` | `swarmauri_executionrecords_default` | `ExecutionCapabilities`, `ExecutionSnapshot`, `DriverStep` |
| `intents` | `swarmauri_intent_default` | `Intent` |
| `invocations` | `swarmauri_invocationrecords_default` | `InvocationContext`, `EdgeAuthorizationBinding`, `InvocationRequest`, `InvocationResult` |
| `run_stores` | `swarmauri_runcheckpoint_default` | `RunCheckpoint` |
| `workflows` | `swarmauri_workflowrecords_default` | `NodeDefinition`, `EdgeDefinition`, `GraphDefinition`, `ServiceBinding` |

The old `swarmauri_core.decisions.Observation` is now `DecisionObservation`. Use `IDecisionObservation` for the contract. This distinguishes a view of allowed actions from an evaluation observation. The former concrete core imports have been removed.

## Updating a snapshot

```python
from swarmauri_core.executions import IExecutionSnapshot
from swarmauri_executionrecords_default import ExecutionSnapshot

snapshot: IExecutionSnapshot = ExecutionSnapshot("run", "task", "local")
paused = snapshot.revised(status="paused")
assert snapshot.status == "ready"
assert ExecutionSnapshot(**paused.to_payload()) == paused
```

Replace `dataclasses.replace(record, ...)` with `record.revised(...)` for validated changes. Records are frozen at the field level. Avoid mutating nested dictionaries. Use `to_payload()` in place of `dataclasses.asdict()` for domain data. Component metadata is excluded. The `execution.v1` checkpoint format and invocation JSON keys stay the same. Use the invocation codec for strict envelope and correlation checks.

Custom `BoundInvokerBase` adapters must set `result_type` to the invocation result implementation and declare the concrete edge field when accepting dictionaries. Run stores use the checkpoint contract to advance revisions.
