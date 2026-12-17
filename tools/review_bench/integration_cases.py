"""New file-level SDK edits, excluding the historical trial's exact repairs."""

import ast
import json
import posixpath
import sys
import tomllib
from pathlib import Path
from history_cases import EXTRACT, facade, git, files_at, tree, provider_files, revision

MOVE = "5b916d146"
LOCAL = "7efffd58e"


def imports(symbol, module, skip=0, clean=False):
    diff = git("diff", EXTRACT + "^", EXTRACT, "--diff-filter=M", "--", "pkgs/**/*.py")
    paths = [
        d.split(" ")[0]
        for d in diff.split("diff --git a/")[1:]
        if any(
            line.startswith("-from swarmauri_standard.")
            and "." + symbol + " import" in line
            for line in d.splitlines()
        )
    ]
    paths = paths[skip : skip + 8]
    assert paths, symbol
    before = EXTRACT if clean else EXTRACT + "^"
    files = files_at(before, paths)
    for text in files_at(EXTRACT, paths).values():
        assert any(
            isinstance(n, ast.ImportFrom)
            and n.module == module
            and any(a.name == symbol for a in n.names)
            for n in ast.walk(ast.parse(text))
        )
    files.update(provider_files(EXTRACT, [module]))
    goal = f"Finish migration of {symbol} from the legacy swarmauri_standard namespace to its standalone public package root in the supplied Python files. Include tests and examples. Preserve aliases, unrelated symbols and already correct imports. Submit a JSON object mapping only affected relative file paths to the replacement module name, without the import statement."
    return dict(
        kind="imports",
        scope=symbol,
        before=revision(before),
        after=revision(EXTRACT),
        files=files,
        goal=goal,
        gold={} if clean else dict.fromkeys(paths, module),
    )


def dependency(ref, suffix, clean=False):
    name = "swarmauri_" + suffix
    p = next(p for p in tree(ref) if p.endswith("/" + name + "/pyproject.toml"))
    before = ref if clean else ref + "^"
    old = next(p for p in tree(before) if p.endswith("/" + name + "/pyproject.toml"))
    files = {p: files_at(before, [old])[old]}
    after = tomllib.loads(files_at(ref, [p])[p])["tool"]["uv"]["sources"]
    prev = tomllib.loads(files[p])["tool"]["uv"]["sources"]
    gold = {k: v["path"] for k, v in after.items() if prev[k] != v}
    paths = [
        posixpath.normpath(
            posixpath.join(posixpath.dirname(p), v["path"], "pyproject.toml")
        )
        for v in after.values()
    ]
    files.update(files_at(ref, paths))
    goal = f"Restore local dependency resolution for {p} as an independent consumer outside the workspace. Use the included provider manifests. Replace workspace bindings or stale local source paths with valid relative paths. Preserve working sources and unrelated settings. Submit only required corrections as a JSON object mapping dependency names to relative directory paths from the consumer."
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
        facade("323037844", g)
        for g in (
            "agents",
            "skills",
            "decision_providers",
            "intent_resolvers invocations",
        )
    ]
    cases.extend(
        [
            facade("df77fa15f", "invocations"),
            facade(EXTRACT, "prompt_templates task_mgmt_strategies transports"),
            facade(EXTRACT, "dataconnectors documents vectors"),
        ]
    )
    cases.extend(
        imports(s, "swarmauri_" + m)
        for s, m in [
            ("HTMLTagStripParser", "parser_htmltagstrip"),
            ("LpMetric", "metric_lp"),
            ("RoundRobinStrategy", "taskstrategy_roundrobin"),
            ("DeepInfraImgGenModel", "imagegen_deepinfra"),
            ("ServiceRegistry", "serviceregistry_default"),
            ("EuclideanMetric", "metric_euclidean"),
        ]
    )
    cases.extend(
        [
            imports("Document", "swarmauri_document_default", 8),
            imports("Vector", "swarmauri_vector_default", 8),
        ]
    )
    cases.extend(
        dependency(MOVE, s)
        for s in [
            "canon_http",
            "documentstore_redis",
            "embedding_tfidf",
            "vectorstore_tfidf",
        ]
    )
    cases.extend(
        dependency(LOCAL, s) for s in ["documentstore_redis", "vectorstore_tfidf"]
    )
    cases.extend(
        [
            dependency(LOCAL, "embedding_tfidf", True),
            imports("Document", "swarmauri_document_default", 16, True),
            imports("Vector", "swarmauri_vector_default", 16, True),
        ]
    )
    return {f"R{i:02}": c for i, c in enumerate(cases)}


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
