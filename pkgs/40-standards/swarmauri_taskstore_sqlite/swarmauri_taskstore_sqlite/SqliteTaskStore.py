"""SQLite tasks repository with optimistic concurrency."""

from pathlib import Path
from typing import Literal

import json
import sqlite3
from contextlib import closing
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tasks import TaskStoreBase
from swarmauri_base.tasks import TaskRecord
from swarmauri_base.tasks.errors import TaskConflictError


@ComponentBase.register_type(TaskStoreBase, "SqliteTaskStore")
class SqliteTaskStore(TaskStoreBase):
    """Persist tasks in independent, atomic SQLite transactions."""

    type: Literal["SqliteTaskStore"] = "SqliteTaskStore"
    path: Path

    def model_post_init(self, context):
        super().model_post_init(context)
        if str(self.path) == ":memory:":
            raise ValueError("Use an on-disk database for durable records")
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute(
                "CREATE TABLE IF NOT EXISTS tasks "
                "(id TEXT PRIMARY KEY, revision INTEGER NOT NULL, "
                "payload TEXT NOT NULL)"
            )

    def create(self, record):
        if record.revision != 0:
            raise TaskConflictError("New records require revision zero")
        identifier = record.task_id
        with closing(sqlite3.connect(self.path)) as db, db:
            try:
                db.execute(
                    "INSERT INTO tasks VALUES (?, ?, ?)",
                    (identifier, 0, json.dumps(record.to_payload())),
                )
            except sqlite3.IntegrityError as exc:
                raise TaskConflictError("Record already exists") from exc

    def load(self, identifier):
        with closing(sqlite3.connect(self.path)) as db:
            row = db.execute(
                "SELECT payload FROM tasks WHERE id = ?",
                (identifier,),
            ).fetchone()
        if row is None:
            raise KeyError(identifier)
        return TaskRecord(**json.loads(row[0]))

    def save(self, record):
        identifier = record.task_id
        updated = record.revised(revision=record.revision + 1)
        with closing(sqlite3.connect(self.path)) as db, db:
            cursor = db.execute(
                "UPDATE tasks SET revision = ?, payload = ? "
                "WHERE id = ? AND revision = ?",
                (
                    updated.revision,
                    json.dumps(updated.to_payload()),
                    identifier,
                    record.revision,
                ),
            )
            if cursor.rowcount != 1:
                raise TaskConflictError("Stale record revision")
        return updated
