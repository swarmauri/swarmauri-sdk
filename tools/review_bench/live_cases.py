"""Build real scoped projections without changing source repositories."""

from pathlib import Path
import hashlib
import json
import random
import re
import subprocess
import tomllib

ROOT = Path(__file__).resolve().parents[2]
SOURCES = {
    "swarmauri-sdk": (
        ".",
        "swarmauri_typing swarmauri_core swarmauri_middleware_cachecontrol swarmauri_pop_cwt+swarmauri_pop_dpop+swarmauri_pop_x509 swarmauri_tool_dalechallreadability layout_engine monotone_ops mto",
    ),
    "tigrbl": (
        "../../tigrbl/tigrbl",
        "tigrbl_spec tigrbl_model tigrbl_atoms tigrbl tigrbl_engine_inmemcache+tigrbl_engine_inmemory tigrbl_engine_membloom+tigrbl_engine_memdedupe tigrbl_engine_memkv+tigrbl_engine_memlru tigrbl_engine_mempubsub+tigrbl_engine_memqueue tigrbl_engine_memrate tigrbl_engine_rom tigrbl_engine_s3 tigrbl_engine_s3fs tigrbl_client",
    ),
    "tigrbl_auth": (
        "../../tigrbl/tigrbl_auth",
        "tba-cli-identity tba-primitives-identity",
    ),
    "tigrbl_spiffe": ("../../tigrbl/tigrbl_spiffe", "."),
    "peagen": ("../peagen", "links"),
    "tigrcorn": (
        "../../tigrbl/tigrcorn",
        "tigrcorn-asgi tigrcorn-certification tigrcorn-compat tigrcorn-config tigrcorn-contract",
    ),
}
DOCS = ["docs/eda_protocol.md", "docs/storage_adapters_and_publishers.md"]


def git(root, *args):
    return subprocess.check_output(["git", "-C", root, *args]).decode().strip()


def digest(files):
    return hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()


def build(home):
    cases = []
    for repo, (location, scopes) in SOURCES.items():
        root = (ROOT / location).resolve()
        files = set(git(root, "ls-files").splitlines())
        rev = git(root, "rev-parse", "HEAD")
        for scope in scopes.split():
            data = {}

            def include(path):
                assert path in files, path
                src = root / path
                assert src.resolve().is_relative_to(root)
                data[path] = src.read_text(encoding="utf-8-sig")
                return data[path]

            gold = {}
            packages = []
            if scope == "links":
                readme = include("README.md")
                for link in DOCS:
                    assert "](" + link + ")" in readme and not (root / link).exists()
                    (target,) = [f for f in files if Path(f).name == Path(link).name]
                    include(target)
                    gold[link] = target
            else:
                for name in scope.split("+"):
                    (manifest,) = (
                        ["pyproject.toml"]
                        if name == "."
                        else [
                            p
                            for p in files
                            if p.startswith("pkgs/")
                            and p.endswith("/" + name + "/pyproject.toml")
                            and "deprecated" not in p
                        ]
                    )
                    base = Path(manifest).parent
                    packages.append(base.as_posix())
                    meta = tomllib.loads(include(manifest))["project"]
                    (init,) = [
                        (
                            base / src / meta["name"].replace("-", "_") / "__init__.py"
                        ).as_posix()
                        for src in ("", "src")
                        if (
                            root
                            / base
                            / src
                            / meta["name"].replace("-", "_")
                            / "__init__.py"
                        ).is_file()
                    ]
                    content = include(init)
                    matches = re.findall(
                        r"""(?m)^__version__\s*(?:: str)?\s*=\s*["']([^"']+)["']""",
                        content,
                    )
                    if matches and matches != [meta["version"]]:
                        assert len(matches) == 1
                        gold[init] = meta["version"]
                    marker = Path(init).with_name("py.typed").as_posix()
                    if (root / marker).exists():
                        include(marker)
                    elif "Typing :: Typed" in meta.get("classifiers", []):
                        gold[marker] = ""
            assert not git(root, "diff", "--name-only", "HEAD", "--", *data), list(data)
            cases.append(
                dict(
                    repo=repo,
                    revision=rev,
                    scope=scope,
                    packages=packages,
                    files=data,
                    gold=gold,
                    digest=digest(data),
                )
            )
    random.Random(52901).shuffle(cases)
    assert len(cases) == 30 and sum(not c["gold"] for c in cases) == 6
    return {f"R{i:02}": c for i, c in enumerate(cases)}


def materialize(folder, case):
    for name, value in case["files"].items():
        p = folder / name
        p.parent.mkdir(exist_ok=True, parents=True)
        p.write_text(value, encoding="utf-8")


def prepare(home):
    cases = build(home)
    for key, case in cases.items():
        materialize(home / "blind" / key, case)
    (home / "cases.json").write_text(json.dumps(cases))
    print(len(cases), sum(len(c["gold"]) for c in cases.values()))
