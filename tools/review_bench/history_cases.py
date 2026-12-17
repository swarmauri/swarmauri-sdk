"""Project real SDK integration changes onto pinned file scopes."""

import ast
import re
import sys
import json
import subprocess
import tomllib
from functools import cache
from pathlib import Path
from cases import REG

EXTRACT = "2b6c7eedc"
SOURCE = "5bb18eedc"


def git(*args):
    return subprocess.check_output(["git", *args]).decode("utf-8")


@cache
def revision(ref):
    return git("rev-parse", ref + "^{commit}").strip()


@cache
def registry(ref):
    tree = ast.parse(git("show", ref + ":" + REG))
    return next(
        ast.literal_eval(n.value)
        for n in ast.walk(tree)
        if isinstance(n, ast.AnnAssign)
        and getattr(n.target, "id", "") == "FIRST_CLASS_REGISTRY"
    )


@cache
def tree(ref):
    return git("ls-tree", "-r", "--name-only", ref, "pkgs").splitlines()


def changed(ref):
    before = registry(ref + "^")
    return {k: v for k, v in registry(ref).items() if before.get(k) != v}


def package(ref, module):
    paths = [p for p in tree(ref) if p.endswith("/" + module + "/pyproject.toml")]
    assert len(paths) == 1, (module, paths)
    return paths[0].rsplit("/", 1)[0]


def files_at(ref, paths):
    # Batch object reads so a full historical package is inexpensive.
    data = subprocess.check_output(
        ["git", "cat-file", "--batch"],
        input="".join(f"{ref}:{path}\n" for path in paths).encode(),
    )
    result = {}
    for path in paths:
        header, data = data.split(b"\n", 1)
        size = int(header.split()[-1])
        result[path] = data[:size].decode().replace("\r\n", "\n")
        data = data[size + 1 :]
    return result


def provider_files(ref, modules):
    dirs = [package(ref, m) + "/" for m in modules]
    return files_at(
        ref,
        [
            p
            for p in tree(ref)
            if any(p.startswith(d) for d in dirs)
            and p.endswith((".py", "pyproject.toml"))
        ],
    )


def facade(ref, groups, clean=False):
    selected = {
        k: v for k, v in changed(ref).items() if k.split(".")[1] in groups.split()
    }
    before = ref if clean else ref + "^"
    files = provider_files(ref, {v.split(".")[0] for v in selected.values()})
    files.update(files_at(before, [REG]))
    contracts = {}
    for p, src in files.items():
        if p.endswith(".toml"):
            for g, entries in tomllib.loads(src)["project"]["entry-points"].items():
                if g.startswith("swarmauri."):
                    for name, target in entries.items():
                        contracts[g + "." + name] = target.replace(":", ".")
    assert selected and contracts == selected, (ref, groups, contracts, selected)
    goal = """Complete the SDK first-class facade rollout for the provider packages in this checkout. Every swarmauri.* entry point declared in the included standalone provider manifests must resolve via FIRST_CLASS_REGISTRY to its package-root export. Preserve unrelated entries. Submit ONLY needed registry upserts as JSON object {fully.qualified.key: module.Symbol} with string keys and values."""
    return dict(
        kind="facade",
        scope=groups,
        before=revision(before),
        after=revision(ref),
        files=files,
        goal=goal,
        gold={} if clean else selected,
    )


def migration(symbol, module, clean=False):
    ref = EXTRACT
    diff = git("diff", ref + "^", ref, "--diff-filter=M", "--", "pkgs/**/*.py")
    paths = [
        d.split(" ")[0]
        for d in diff.split("diff --git a/")[1:]
        if re.search(
            r"^-from swarmauri_standard\.[\w.]+ import " + symbol + r"$", d, re.M
        )
    ]
    paths = paths[:8]
    assert paths
    before = ref if clean else ref + "^"
    files = files_at(before, paths)
    after = files_at(ref, paths)
    for path in paths:
        assert f"from {module} import {symbol}" in after[path], path
    files.update(provider_files(ref, [module]))
    goal = f"""Finish the standalone {symbol} migration. Update every direct legacy from-import of {symbol} in the supplied consumer Python sources, including examples or tests, to the provided standalone distribution's public package root. Keep all other imports and behavior unchanged. Submit only required import rewrites as a JSON object mapping repository-relative file paths to the new module name (just the module, no import statement)."""
    return dict(
        kind="imports",
        scope=symbol,
        before=revision(before),
        after=revision(ref),
        files=files,
        goal=goal,
        gold={} if clean else dict.fromkeys(paths, module),
    )


def dependency(suffix, clean=False):
    ref = SOURCE
    before = ref if clean else ref + "^"
    name = "swarmauri_" + suffix
    p = package(ref, name) + "/pyproject.toml"
    files = files_at(before, [p])
    after = tomllib.loads(files_at(ref, [p])[p])["tool"]["uv"]["sources"]
    old = tomllib.loads(files[p])["tool"]["uv"]["sources"]
    gold = {k: v["path"] for k, v in after.items() if old[k] != v}
    dirs = [
        str(Path(package(ref, name), v["path"]).as_posix())
        for v in after.values()
        if "path" in v
    ]
    import posixpath

    paths = [posixpath.normpath(d) + "/pyproject.toml" for d in dirs]
    files.update(files_at(ref, [f for f in paths if f in tree(ref)]))
    goal = f"""Restore independent local uv resolution for pkgs/90-deprecated/{name}. It is outside the workspace. Replace only workspace-only source bindings with editable relative paths to the corresponding local package directories. Preserve already working entries. Submit a JSON object mapping dependency name to new relative directory path from this package. The patch engine sets editable=true."""
    return dict(
        kind="sources",
        scope=p,
        before=revision(before),
        after=revision(ref),
        files=files,
        goal=goal,
        gold=gold,
    )


def build():
    cases = [
        facade(EXTRACT, g)
        for g in (
            "chains",
            "chunkers",
            "parsers",
            "embeddings",
            "image_gens",
            "prompts",
            "pipelines service_registries state swarms",
        )
    ]
    cases.extend(
        facade("657272fcf", g) for g in ("metrics", "geo_stores", "image_stores")
    )
    cases.extend(
        [facade("7e8e5012c", "measurements"), facade("ae6617dec", "skills tools")]
    )
    cases.extend(
        migration(s, m)
        for s, m in [
            ("Document", "swarmauri_document_default"),
            ("Vector", "swarmauri_vector_default"),
            ("Program", "swarmauri_program_default"),
            ("retry_on_status_codes", "swarmauri_retry_http"),
            ("CosineSimilarity", "swarmauri_similarity_cosine"),
            ("TfidfEmbedding", "swarmauri_embedding_local_tfidf"),
        ]
    )
    cases.extend(
        dependency(s)
        for s in ("documentstore_redis", "embedding_tfidf", "vectorstore_tfidf")
    )
    cases.extend(
        [
            facade(EXTRACT, "measurements", True),
            facade("657272fcf", "vector_stores embeddings", True),
            facade(EXTRACT, "loggers logger_formatters rate_limits", True),
        ]
    )
    return {f"H{i:02}": c for i, c in enumerate(cases)}


if __name__ == "__main__":
    home = Path(sys.argv[1])
    cases = build()
    for task, c in cases.items():
        print(task, c["scope"], len(c["files"]), len(c["gold"]))
        for path, src in c["files"].items():
            p = home / "blind" / task / path
            p.parent.mkdir(exist_ok=True, parents=True)
            p.write_bytes(src.encode())
        (home / "blind" / task / "GOAL.txt").write_text(c["goal"])
    (home / "cases.json").write_text(json.dumps(cases))
