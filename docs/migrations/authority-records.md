# Migrating authority records

Declare `swarmauri_base` for constructors and `swarmauri_core` for annotations. Shared values no longer have separate component bases, entry points or resource tags. Use the existing behavioral components for permission evaluation, grant issuance, persistence and credential operations.

| Module in swarmauri_base | Shared values |
| --- | --- |
| `permissions` | Permission, AuthorizationDecision |
| `tasks` | TaskRecord |
| `delegation` | Grant, DelegatedCredential |
| `credential_use` | CredentialRef, CredentialTarget, CredentialRequest, CredentialUseResult, VaultStatus |
| `pop` | HttpParts, CnfBinding, PoPVerifyPolicy |

## Construction and persistence

```python
from swarmauri_base.permissions import Permission
from swarmauri_base.tasks import TaskRecord

permission = Permission("read", "doc:123", "acme")
task = TaskRecord("review", "alice", "acme", (permission,), 2000000000)
paused = task.revised(status="paused")
assert task.status == "active"
assert paused.status == "paused"
assert permission.target == "doc:123"
assert permission.to_payload()["resource"] == permission.target
assert TaskRecord(**task.to_payload()) == task
```

- Read the protected object from `permission.target`. The component tag has been removed. Existing positional arguments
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
uv run --locked --directory pkgs/90-demos/swarmauri_demo_attenuating_delegation demo-attenuating-delegation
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
owners migrate. Base tests check value contracts and round trips. The facade retains discovery for behavioral variants.
