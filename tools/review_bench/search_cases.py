"""Separate six-scope diagnostic on unused historical edits."""

from focused_cases import facade, imports, retry, dependency
from pathlib import Path
import sys
import json


def build():
    scopes = [
        facade("ef735df6b"),
        facade("559eb4f43"),
        imports("Vector", "swarmauri_vector_default", 32),
        imports("Document", "swarmauri_document_default", 48),
        retry(32),
        dependency("7efffd58e", "embedding_tfidf"),
    ]
    return {f"S{i}": c for i, c in enumerate(scopes)}


if __name__ == "__main__":
    home = Path(sys.argv[1])
    for task, c in build().items():
        print(task, len(c["gold"]))
        for f, text in c["files"].items():
            p = home / "blind" / task / f
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(text.encode())
        (home / "blind" / task / "GOAL.txt").write_text(c["goal"])
    (home / "cases.json").write_text(json.dumps(build()))
