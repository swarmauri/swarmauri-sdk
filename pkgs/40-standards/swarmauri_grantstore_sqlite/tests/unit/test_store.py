import json
import sqlite3
import time
from contextlib import closing
import pytest
from swarmauri_permission_default import Permission
from swarmauri_delegationrecords_default import Grant
from swarmauri_base.delegation.errors import GrantConflictError
from swarmauri_grantstore_sqlite import SqliteGrantStore

pytestmark = pytest.mark.unit


def test_restart_preserves_ancestry_and_revocation(tmp_path):
    path = tmp_path / "grants.db"
    store = SqliteGrantStore(path=path)
    root = Grant(
        "root",
        "task",
        "alice",
        "A",
        "tenant",
        (Permission("read", "doc", "tenant"),),
        int(time.time()) + 60,
        2,
    )
    child = root.revised(
        grant_id="child", parent_id="root", holder="B", remaining_depth=1
    )
    store.create(root)
    with closing(sqlite3.connect(path)) as db:
        payload = json.loads(
            db.execute("SELECT payload FROM grants").fetchone()[0]
        )
    assert payload["permissions"] == [
        {"action": "read", "resource": "doc", "tenant": "tenant"}
    ]
    assert set(payload) == set(root.to_payload())
    assert "type" not in payload
    store.create(child)
    reopened = SqliteGrantStore(path=path)
    assert reopened.load("child").parent_id == "root"
    assert reopened.save(root.revised(revoked=True)).revision == 1
    with pytest.raises(GrantConflictError):
        store.save(root)
    assert store.load("root").revoked
