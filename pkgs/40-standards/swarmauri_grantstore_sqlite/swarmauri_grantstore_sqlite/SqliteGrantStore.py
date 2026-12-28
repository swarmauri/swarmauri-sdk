"""SQLite grants repository with optimistic concurrency."""

from pathlib import Path
from typing import Literal

import json
import sqlite3
from contextlib import closing
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.delegation import GrantStoreBase
from swarmauri_base.delegation import Grant
from swarmauri_base.delegation.errors import GrantConflictError


@ComponentBase.register_type(GrantStoreBase, "SqliteGrantStore")
class SqliteGrantStore(GrantStoreBase):
    """Persist grants in independent, atomic SQLite transactions."""

    type: Literal["SqliteGrantStore"] = "SqliteGrantStore"
    path: Path

    def model_post_init(self, context):
        super().model_post_init(context)
        if str(self.path) == ":memory:":
            raise ValueError("Use an on-disk database for durable records")
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute(
                "CREATE TABLE IF NOT EXISTS grants "
                "(id TEXT PRIMARY KEY, revision INTEGER NOT NULL, "
                "payload TEXT NOT NULL)"
            )

    def create(self, record):
        if record.revision != 0:
            raise GrantConflictError("New records require revision zero")
        identifier = record.grant_id
        with closing(sqlite3.connect(self.path)) as db, db:
            try:
                db.execute(
                    "INSERT INTO grants VALUES (?, ?, ?)",
                    (identifier, 0, json.dumps(record.to_payload())),
                )
            except sqlite3.IntegrityError as exc:
                raise GrantConflictError("Record already exists") from exc

    def load(self, identifier):
        with closing(sqlite3.connect(self.path)) as db:
            row = db.execute(
                "SELECT payload FROM grants WHERE id = ?",
                (identifier,),
            ).fetchone()
        if row is None:
            raise KeyError(identifier)
        return Grant(**json.loads(row[0]))

    def save(self, record):
        identifier = record.grant_id
        updated = record.revised(revision=record.revision + 1)
        with closing(sqlite3.connect(self.path)) as db, db:
            cursor = db.execute(
                "UPDATE grants SET revision = ?, payload = ? "
                "WHERE id = ? AND revision = ?",
                (
                    updated.revision,
                    json.dumps(updated.to_payload()),
                    identifier,
                    record.revision,
                ),
            )
            if cursor.rowcount != 1:
                raise GrantConflictError("Stale record revision")
        return updated
