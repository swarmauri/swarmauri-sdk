import json
import sqlite3
import time
from contextlib import closing
import pytest
from swarmauri_permission_default import Permission
from swarmauri_taskrecord_default import TaskRecord
from swarmauri_base.tasks.errors import TaskConflictError
from swarmauri_taskstore_sqlite import SqliteTaskStore

pytestmark = pytest.mark.unit


def test_restart_and_atomic_revision_conflicts(tmp_path):
    path = tmp_path / "tasks.db"
    first = SqliteTaskStore(path=path)
    task = TaskRecord(
        "task",
        "alice",
        "tenant",
        (Permission("read", "doc", "tenant"),),
        int(time.time()) + 60,
    )
    first.create(task)
    with closing(sqlite3.connect(path)) as db:
        payload = json.loads(
            db.execute("SELECT payload FROM tasks").fetchone()[0]
        )
    assert payload["permissions"] == [
        {"action": "read", "resource": "doc", "tenant": "tenant"}
    ]
    assert set(payload) == set(task.to_payload())
    assert "type" not in payload
    second = SqliteTaskStore(path=path)
    assert second.load("task") == task
    changed = second.save(task.revised(status="paused"))
    assert changed.revision == 1
    with pytest.raises(TaskConflictError):
        first.save(task.revised(status="stopped"))
    with pytest.raises(TaskConflictError):
        first.create(task)
    assert first.load("task").status == "paused"
    with pytest.raises(KeyError):
        first.load("unknown")
