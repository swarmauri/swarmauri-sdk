"""Fresh historical projections for the focused evidence trial."""

import ast
import json
import sys
from pathlib import Path
import tomllib
from history_cases import EXTRACT, git, revision, provider_files, files_at
from integration_cases import imports, dependency

OLD_REG = "pkgs/swarmauri/swarmauri/plugin_citizenship_registry.py"


def registry(ref):
    tree = ast.parse(git("show", ref + ":" + OLD_REG))
    return next(
        ast.literal_eval(n.value)
        for n in ast.walk(tree)
        if isinstance(n, ast.AnnAssign)
        and getattr(n.target, "id", "") == "FIRST_CLASS_REGISTRY"
    )


def facade(ref, clean=False):
    parent = registry(ref + "^")
    edits = {k: v for k, v in registry(ref).items() if parent.get(k) != v}
    before = ref if clean else ref + "^"
    files = provider_files(ref, {v.split(".")[0] for v in edits.values()})
    files.update(files_at(before, [OLD_REG]))
    contracts = {
        g + "." + k: v.replace(":", ".")
        for p, text in files.items()
        if p.endswith(".toml")
        for g, z in tomllib.loads(text)["project"]["entry-points"].items()
        if g.startswith("swarmauri.")
        for k, v in z.items()
    }
    assert contracts == edits and edits
    return dict(
        kind="facade",
        scope="rollout",
        before=revision(before),
        after=revision(ref),
        files=files,
        gold={} if clean else edits,
        goal="Finish the first-class facade rollout for the standalone packages in this checkout. Every swarmauri.* provider entry point in their manifests must have its package-root binding in FIRST_CLASS_REGISTRY. Preserve unrelated mappings. Return only needed upserts as a JSON object mapping fully qualified keys to module.Symbol strings.",
    )


def retry(skip, clean=False):
    name = "retry_on_status_codes"
    module = "swarmauri_retry_http"
    diff = git("diff", EXTRACT + "^", EXTRACT, "--diff-filter=M", "--", "pkgs/**/*.py")
    paths = [
        d.split(" ")[0]
        for d in diff.split("diff --git a/")[1:]
        if "-from swarmauri_standard.utils.retry_decorator import retry_on_status_codes"
        in d
    ][skip : skip + 8]
    before = EXTRACT if clean else EXTRACT + "^"
    files = files_at(before, paths)
    assert paths and all(
        f"from {module} import {name}" in s for s in files_at(EXTRACT, paths).values()
    )
    files.update(provider_files(EXTRACT, [module]))
    return dict(
        kind="imports",
        scope=name,
        before=revision(before),
        after=revision(EXTRACT),
        files=files,
        gold={} if clean else dict.fromkeys(paths, module),
        goal="Migrate direct legacy swarmauri_standard imports of retry_on_status_codes in the supplied files to the standalone public package root. Preserve aliases and unrelated imports. Return only needed edits as a JSON object mapping each relative file path to the new module name.",
    )


def editable(suffix):
    c = dependency("c20a2d935", suffix)
    names = (
        []
        if suffix == "canon_http"
        else ["swarmauri_core", "swarmauri_base", "swarmauri_standard"]
    )
    c["editable"] = names or ["*"]
    targets = ", ".join(names) if names else "all local Swarmauri transports"
    c["goal"] = (
        f"Enable editable local uv development in the independent consumer {c['scope']} for {targets}. Resolve each scoped source to its actual provider directory. Correct workspace-only or non-editable bindings even when their existing paths are valid. Preserve unrelated entries. The patch engine sets editable=true. Submit only needed changes as a JSON object mapping dependency names to relative directory paths from the consumer."
    )
    assert not names or set(names) == set(c["gold"])
    return c


def build():
    cases = [
        facade(ref)
        for ref in (
            "04d7f8fb8",
            "8bb2d46bf",
            "0cdd99b0d",
            "ce42d1831",
            "b9e7e45b3",
            "c9deed066",
            "dc4befd91",
            "a359d5425",
        )
    ]
    cases.extend(
        imports(
            "CosineSimilarityComparator", "swarmauri_vectorstorecomparator_cosine", i
        )
        for i in (0, 8)
    )
    cases.append(imports("TfidfVectorStore", "swarmauri_vectorstore_local_tfidf"))
    cases.extend(
        imports("Document", "swarmauri_document_default", i) for i in (24, 32, 40)
    )
    cases.extend(
        [imports("Vector", "swarmauri_vector_default", 24), retry(8), retry(16)]
    )
    cases.extend(
        editable(s)
        for s in (
            "documentstore_redis",
            "embedding_tfidf",
            "vectorstore_tfidf",
            "canon_http",
        )
    )
    cases.extend(
        [facade("995f44888", True), retry(24, True), facade("89ce31013", True)]
    )
    return {f"V{i:02}": case for i, case in enumerate(cases)}


if __name__ == "__main__":
    home = Path(sys.argv[1])
    cases = build()
    for task, case in cases.items():
        print(task, len(case["files"]), len(case["gold"]))
        for name, src in case["files"].items():
            path = home / "blind" / task / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(src.encode())
        (home / "blind" / task / "GOAL.txt").write_text(case["goal"])
    (home / "cases.json").write_text(json.dumps(cases))
