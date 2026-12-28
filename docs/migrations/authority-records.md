# Migrating authority records

Use the matching SDK workspace versions together. The old concrete imports
from `swarmauri_core` have been removed. Core exports abstract contracts for
annotations. Consumers that construct records must declare the owning package
as a dependency.

| Contract in core | Base in swarmauri_base | Concrete import |
| --- | --- | --- |
| `permissions.IPermission` | `permissions.PermissionBase` | `swarmauri_permission_default.Permission` |
| `permissions.IAuthorizationDecision` | `permissions.AuthorizationDecisionBase` | `swarmauri_permission_default.AuthorizationDecision` |
| `tasks.ITaskRecord` | `tasks.TaskRecordBase` | `swarmauri_taskrecord_default.TaskRecord` |
| `delegation.IGrant` | `delegation.GrantBase` | `swarmauri_delegationrecords_default.Grant` |
| `delegation.IDelegatedCredential` | `delegation.DelegatedCredentialBase` | `swarmauri_delegationrecords_default.DelegatedCredential` |

## Construction and persistence

```python
from swarmauri_permission_default import Permission
from swarmauri_taskrecord_default import TaskRecord

permission = Permission("read", "doc:123", "acme")
task = TaskRecord("review", "alice", "acme", (permission,), 2000000000)
paused = task.revised(status="paused")
assert task.status == "active"
assert paused.status == "paused"
assert permission.target == "doc:123"
assert permission.to_payload()["resource"] == permission.target
assert TaskRecord(**task.to_payload()) == task
```

- Read the protected object from `permission.target`. The SDK reserves
  `permission.resource` for the component kind. Existing positional arguments
  and the legacy `resource=` constructor keyword still work.
- Use `record.to_payload()` in place of `dataclasses.asdict(record)` for
  persistence and signed claims. Component metadata remains outside the wire
  format. A credential payload contains its token and must stay out of logs.
- Replace `dataclasses.replace(task, status="paused")` with
  `task.revised(status="paused")`. Grants support the same validated update
  method. Save with the store to advance the revision.
- To serialize an invocation request, use the default invoker's
  `codec.encode_request` and `codec.decode_request` functions. The nested
  permission keeps the action, resource and tenant keys.

## Verify the transition

From the repository root, run the offline delegation example.

```sh
uv run --package swarmauri_delegation_attenuating --directory pkgs/40-standards/swarmauri_delegation_attenuating python examples/delegation_demo.py
```

The editor can write the document. The reviewer can read it until the parent
grant is revoked. The demo also checks denied writes, other documents, other
tenants and delegation beyond the depth limit. It assumes authenticated
callers and uses temporary SQLite stores and locally issued JWTs.

## Architecture checks

The [interface boundary tests](../../pkgs/10-interfaces/swarmauri_core/tests/unit/test_interface_boundary.py)
check source imports, runtime abstract status, phase 1 exports and interface
method bodies. The explicit legacy list covers existing classes outside this
migration and the retained conflict exceptions. Remove entries as their
owners migrate. Each kernel package tests its entry points and exact base
order. The facade tests check namespace and citizenship registration.
