"""Offline indexing and source-aware search for a local workspace."""

import argparse
from contextlib import closing
from hashlib import blake2b, sha256
import json
from pathlib import Path
import re
import sqlite3
import tomllib

from swarmauri_core.vector_stores.IVectorStore import IVectorStore
from swarmauri_document_default import Document
from swarmauri_embedding_workspace.WorkspaceEmbedding import (
    WorkspaceChunk,
    WorkspaceEmbedding,
    workspace_path,
)
from swarmauri_vector_default import Vector

from .WorkspaceVectorStore import WorkspaceVectorStore

_DIMENSIONS = 1024
_MAX_BYTES = 1024 * 1024
_LINES = 40


class _SQLiteDocuments(IVectorStore):
    """Persist the manifest and supplied vectors in one transaction."""

    def __init__(self, db: sqlite3.Connection):
        self.db = db

    def add_document(self, document):
        self.db.execute(
            "INSERT INTO workspace_documents VALUES (?, ?, ?, ?)",
            (
                document.id,
                document.content,
                json.dumps(document.metadata),
                json.dumps(document.embedding.value, allow_nan=False),
            ),
        )

    def add_documents(self, documents):
        for document in documents:
            self.add_document(document)

    def update_document(self, doc_id, updated_document):
        self.delete_document(doc_id)
        self.add_document(updated_document)

    def delete_document(self, doc_id):
        self.db.execute(
            "DELETE FROM workspace_documents WHERE id=?", (doc_id,)
        )

    def get_document(self, doc_id):
        row = self.db.execute(
            "SELECT content, metadata, vector "
            "FROM workspace_documents WHERE id=?",
            (doc_id,),
        ).fetchone()
        if row is None:
            return None
        return Document(
            id=doc_id,
            content=row[0],
            metadata=json.loads(row[1]),
            embedding=Vector(value=json.loads(row[2])),
        )

    def get_all_documents(self):
        return [
            self.get_document(key)
            for (key,) in self.db.execute("SELECT id FROM workspace_documents")
        ]

    def clear_documents(self):
        self.db.execute("DELETE FROM workspace_documents")

    def document_count(self):
        return self.db.execute(
            "SELECT count(*) FROM workspace_documents"
        ).fetchone()[0]


def _encode(text: str) -> Vector:
    """Use deterministic token counts across processes and Python versions."""
    values = [0] * _DIMENSIONS
    for word in re.findall(r"[^\W_]+", text.casefold()) or [text]:
        digest = blake2b(word.encode(), digest_size=8).digest()
        values[int.from_bytes(digest, "big") % _DIMENSIONS] += 1
    return Vector(value=values)


def _read(path: str, database: Path) -> str:
    source = Path(workspace_path(path)).resolve(strict=True)
    if not source.is_relative_to(Path.cwd()) or not source.is_file():
        raise ValueError("expected a regular file inside the workspace")
    if source.samefile(database):
        raise ValueError("cannot index the database itself")
    with source.open("rb") as stream:
        data = stream.read(_MAX_BYTES + 1)
    if len(data) > _MAX_BYTES or b"\0" in data:
        raise ValueError("expected UTF-8 text up to 1 MiB per file")
    return data.decode("utf-8-sig")


def _index(store, path, text, *, package=False):
    lines = text.splitlines()
    revision = sha256(text.encode()).hexdigest()
    if package:
        project = tomllib.loads(text)["project"]
        content = " ".join(
            [
                project["name"],
                project.get("version", ""),
                project.get("description", ""),
                *project.get("keywords", []),
            ]
        )
        chunks = [WorkspaceChunk(path, 0, 1, content, 1, len(lines))]
    else:
        total = (len(lines) + _LINES - 1) // _LINES
        if total > 1024:
            raise ValueError("expected at most 40960 lines per file")
        chunks = [
            WorkspaceChunk(
                path,
                i,
                total,
                "\n".join(lines[start : start + _LINES]),
                start + 1,
                min(start + _LINES, len(lines)),
            )
            for i, start in enumerate(range(0, len(lines), _LINES))
        ]
    store.replace_file(path, revision, chunks)


def _plain(text):
    return "".join(c if c.isprintable() else "?" for c in text)


def _run(args, db):
    db.execute("PRAGMA trusted_schema = OFF")
    writing = args.command != "search"
    db.execute("BEGIN IMMEDIATE" if writing else "BEGIN")
    if writing:
        db.execute(
            "CREATE TABLE IF NOT EXISTS workspace_documents "
            "(id TEXT PRIMARY KEY, content TEXT, metadata TEXT, vector TEXT)"
        )
    store = WorkspaceVectorStore(
        workspace="workspace-cli",
        backend=_SQLiteDocuments(db),
        embedding=WorkspaceEmbedding(
            content_encoder=_encode,
            content_dimensions=_DIMENSIONS,
            encoder_revision="blake2b-tokens-v1",
        ),
    )
    if args.command == "search":
        if not args.query.strip() or not 1 <= args.top_k <= 100:
            raise ValueError(
                "provide a nonblank query and top-k from 1 to 100"
            )
        hits = store.search(args.query, args.top_k, path_scope=args.path)
        results = [dict(doc.metadata, content=doc.content) for doc in hits]
        if args.json:
            print(json.dumps(results))
        else:
            for result in results:
                snippet = " ".join(result["content"].split())[:160]
                print(
                    f"{_plain(result['path'])}:{result['start_line']}-"
                    f"{result['end_line']}  {_plain(snippet)}"
                )
        return
    if args.command == "index-packages":
        manifest = workspace_path(args.manifest)
        members = tomllib.loads(_read(manifest, args.db))["tool"]["uv"][
            "workspace"
        ]["members"]
        if not isinstance(members, list):
            raise ValueError("expected a list of workspace members")
        for member in members:
            path = (
                Path(manifest).parent
                / workspace_path(member)
                / "pyproject.toml"
            ).as_posix()
            _index(store, path, _read(path, args.db), package=True)
    else:
        for name in args.files:
            path = workspace_path(name)
            if args.command == "remove":
                store.replace_file(path, "removed", [])
            else:
                _index(store, path, _read(path, args.db))


def main(argv=None):
    """Run the installed workspace-vectorstore command."""
    parser = argparse.ArgumentParser(
        prog="workspace-vectorstore", description=__doc__
    )
    parser.add_argument(
        "--db", required=True, type=Path, help="local SQLite index"
    )
    commands = parser.add_subparsers(dest="command", required=True)
    for name, help_text in (
        ("index", "add or replace UTF-8 files"),
        ("remove", "forget indexed paths without deleting files"),
    ):
        command = commands.add_parser(name, help=help_text)
        command.add_argument(
            "files", nargs="+", help="workspace-relative paths"
        )
    packages = commands.add_parser(
        "index-packages",
        help="index metadata for explicit uv workspace members",
    )
    packages.add_argument(
        "manifest", help="relative path to workspace pyproject.toml"
    )
    search = commands.add_parser(
        "search", help="retrieve ranked source chunks"
    )
    search.add_argument("query")
    search.add_argument("--top-k", type=int, default=5)
    search.add_argument("--path", help="restrict to a file or directory")
    search.add_argument(
        "--json", action="store_true", help="emit complete JSON hits"
    )
    args = parser.parse_args(argv)
    mode = {"search": "ro", "remove": "rw"}.get(args.command, "rwc")
    uri = args.db.resolve().as_uri() + "?mode=" + mode
    try:
        with closing(sqlite3.connect(uri, uri=True)) as db, db:
            _run(args, db)
    except (OSError, ValueError, sqlite3.Error, KeyError, TypeError) as exc:
        parser.error(_plain(str(exc)))


if __name__ == "__main__":
    main()
