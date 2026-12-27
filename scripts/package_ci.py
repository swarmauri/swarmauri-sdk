"""Build package test matrices for changed files."""

import json
import os
import sys
import tomllib
from pathlib import Path

from scripts.package_evidence import filter_matrix
from scripts.pypi_environment import ARCHIVED


def select_packages(packages, changes: bytes):
    package_roots = {
        Path(entry["path"]) for entry in packages if entry["layer"] not in ARCHIVED
    }
    selected = set()
    for file in changes.split(b"\0"):
        if not file:
            continue
        path = Path(os.fsdecode(file))
        if path.suffix in {".md", ".rst"}:
            continue
        for parent in path.parents:
            if parent in package_roots:
                selected.add(parent.relative_to("pkgs").as_posix())
                break

    entries = [{"package_path": name, "tests": ""} for name in sorted(selected)]
    return entries


# Median runner seconds for jobs taking at least two minutes in Actions
# runs 50674862182, 50689058581, 50696607412 and 50755223332. Refresh
# from completed uncached jobs. Hints affect order only, never selection.
LONG_JOBS = {
    "20-bases/swarmauri_base": 140,
    "30-standard-kernel/swarmauri_standard": 268,
    "40-standards/swarmauri_embedding_doc2vec": 367,
    "40-standards/swarmauri_embedding_nmf": 150,
    "40-standards/swarmauri_evaluatorpool_accessibility": 336,
    "40-standards/swarmauri_vectorstore_doc2vec": 353,
    "50-community/swarmauri_embedding_mlm": 426,
    "50-community/swarmauri_measurement_mutualinformation": 154,
    "50-community/swarmauri_parser_bertembedding": 325,
    "50-community/swarmauri_parser_entityrecognition": 143,
    "50-community/swarmauri_parser_textblob": 151,
    "50-community/swarmauri_toolkit_mcpclient": 124,
    "50-community/swarmauri_vectorstore_annoy": 438,
    "50-community/swarmauri_vectorstore_cloudweaviate": 384,
    "50-community/swarmauri_vectorstore_duckdb": 400,
    "50-community/swarmauri_vectorstore_mlm": 438,
    "50-community/swarmauri_vectorstore_persistentchromadb": 348,
    "50-community/swarmauri_vectorstore_pinecone": 448,
    "50-community/swarmauri_vectorstore_qdrant": 384,
    "50-community/swarmauri_vectorstore_redis": 378,
    "80-facades/swarmauri": 316,
}


def schedule(entries):
    """Start long jobs early, interleaving lighter installs to limit I/O bursts."""
    heavy = []
    other = []
    for entry in entries:
        (heavy if entry["package_path"] in LONG_JOBS else other).append(entry)
    heavy.sort(key=lambda entry: -LONG_JOBS[entry["package_path"]])
    ordered = []
    for i, entry in enumerate(heavy):
        ordered.append(entry)
        ordered.extend(other[3 * i : 3 * i + 3])
    return ordered + other[3 * len(heavy) :]


MATRICES = ("matrix", "overflow_matrix", "matrix_3", "matrix_4")


# This is a scheduling hint only. uv always installs the locked graph.
NATIVE = {
    "40-standards/swarmauri_embedding_doc2vec",
    "40-standards/swarmauri_vectorstore_doc2vec",
    *(
        f"50-community/swarmauri_vectorstore_{backend}"
        for backend in (
            "annoy",
            "cloudweaviate",
            "duckdb",
            "persistentchromadb",
            "pinecone",
            "qdrant",
            "redis",
        )
    ),
}


def partition(entries):
    """Only amortize a shared build when at least two consumers remain."""
    native = [entry for entry in entries if entry["package_path"] in NATIVE]
    if len(native) < 2:
        return entries, []
    return [entry for entry in entries if entry["package_path"] not in NATIVE], native


def dispatch_groups(entries):
    """Keep ten slots fed while the native build runs, then interleave consumers."""
    ordinary, consumers = partition(entries)
    if not consumers:
        return ordinary, []
    # Leave as many ordinary jobs as necessary outside the second matrix
    # to respect GitHub's 256 entry ceiling, including overflow workloads.
    boundary = max(32, len(entries) - 256)
    tail = ordinary[boundary:]
    gated = []
    for index, entry in enumerate(consumers):
        gated.append({**entry, "native": True})
        gated.extend(tail[2 * index : 2 * index + 2])
    return ordinary[:boundary], gated + tail[2 * len(consumers) :]


def member_changes(packages, members):
    eligible = {
        Path(p["path"]).relative_to("pkgs").as_posix()
        for p in packages
        if p["layer"] not in ARCHIVED
    }
    if (
        not isinstance(members, list)
        or not members
        or any(not isinstance(m, str) or m not in eligible for m in members)
    ):
        raise ValueError("Expected a nonempty array of active catalog members")
    return b"".join(os.fsencode(f"pkgs/{m}/pyproject.toml") + b"\0" for m in members)


def main():
    with open("index.toml", "rb") as catalog:
        packages = tomllib.load(catalog)["packages"]
    if sys.argv[1:] == ["--write-members"]:
        changes = member_changes(packages, json.loads(os.environ["MEMBERS_JSON"]))
        Path("changed_files.bin").write_bytes(changes)
        return
    entries = select_packages(packages, Path("changed_files.bin").read_bytes())
    remaining = schedule(filter_matrix(entries))
    print(
        f"Selected {len(entries)}, reused {len(entries) - len(remaining)}, testing {len(remaining)} packages."
    )
    if len(remaining) > 256 * len(MATRICES):
        raise SystemExit("More jobs than available matrices. Add a validation matrix.")
    remaining, native = dispatch_groups(remaining)
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        # Prior pytest evidence never exempts a selected package from lint.
        members = [entry["package_path"] for entry in entries]
        facade = any(
            entry["package_path"] == "80-facades/swarmauri"
            for entry in remaining + native
        )
        print(f"registry_benchmark={str(facade).lower()}", file=output)
        print(f"lint_members={json.dumps(members)}", file=output)
        print(f"native={json.dumps(native, separators=(',', ':'))}", file=output)
        for i, name in enumerate(MATRICES):
            chunk = remaining[i * 256 : (i + 1) * 256]
            print(f"{name}={json.dumps(chunk, separators=(',', ':'))}", file=output)


if __name__ == "__main__":
    main()
