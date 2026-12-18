"""Build scoped patch candidates and inspect archives in isolation."""

import ast
import difflib
import io
import os
import subprocess
import sys
import tarfile
import zipfile
import json
import tomllib
from pathlib import Path
from uuid import uuid4
from email.parser import BytesParser
from live_cases import ROOT, SOURCES


def copy_tracked(root, rev, folder, base):
    raw = subprocess.check_output(
        ["git", "-C", root, "archive", "--format=tar", rev, "--", base.as_posix()]
    )
    with tarfile.open(fileobj=io.BytesIO(raw)) as tar:
        for item in tar:
            if not item.isfile():
                continue
            rel = Path(item.name).relative_to(base)
            target = folder / rel
            assert target.resolve().is_relative_to(folder.resolve())
            assert not target.exists()
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(tar.extractfile(item).read())


def artifacts(folder, phase, rel):
    out = folder.parent / phase
    env = dict(
        os.environ, UV_CACHE_DIR=str(ROOT / "pkgs/.uv-cache"), UV_LINK_MODE="copy"
    )
    proc = subprocess.run(
        [
            "uv",
            "build",
            "--offline",
            "--no-config",
            "--no-sources",
            "--out-dir",
            str(out),
        ],
        cwd=folder,
        env=env,
        capture_output=True,
        timeout=80,
    )
    if proc.returncode:
        (folder.parent / (phase + ".log")).write_bytes(proc.stderr)
        return {"error": "build failed"}
    (wheel,) = out.glob("*.whl")
    (sdist,) = out.glob("*.tar.gz")
    dest = rel.as_posix().removeprefix("src/")
    with zipfile.ZipFile(wheel) as z, tarfile.open(sdist) as tar:
        (meta,) = [n for n in z.namelist() if n.endswith(".dist-info/METADATA")]
        result = dict(
            wheel=dest in z.namelist(),
            sdist=any(n.endswith("/" + rel.as_posix()) for n in tar.getnames()),
            version=BytesParser().parsebytes(z.read(meta))["Version"],
        )
        if rel.name == "__init__.py" and result["wheel"]:
            (node,) = [
                n
                for n in ast.parse(z.read(dest)).body
                if isinstance(n, ast.Assign)
                and any(
                    isinstance(t, ast.Name) and t.id == "__version__" for t in n.targets
                )
            ]
            result["literal"] = ast.literal_eval(node.value)
    return result


def run(home):
    patches = home / "patches"
    patches.mkdir(exist_ok=True)
    records = {}
    build_root = home / "builds" / uuid4().hex
    for key, c in sorted(json.loads((home / "cases.json").read_text()).items()):
        if not c["gold"]:
            continue
        root = (ROOT / SOURCES[c["repo"]][0]).resolve()
        rev = c["revision"]
        patch = []
        docs = c["files"].get("README.md")
        if c["scope"] == "links":
            new = docs
            for old, target in c["gold"].items():
                new = new.replace("](" + old + ")", "](" + target + ")")
                assert (root / target).is_file()
            patch.extend(
                difflib.unified_diff(
                    docs.splitlines(True),
                    new.splitlines(True),
                    "a/README.md",
                    "b/README.md",
                )
            )
        builds = []
        for i, (path, value) in enumerate(c["gold"].items()):
            if c["scope"] == "links":
                continue
            (base,) = [
                Path(f).parent
                for f in c["files"]
                if f.endswith("pyproject.toml") and Path(f).parent in Path(path).parents
            ]
            rel = Path(path).relative_to(base)
            folder = build_root / (key + str(i)) / "source"
            copy_tracked(root, rev, folder, base)
            meta = tomllib.loads(
                (folder / "pyproject.toml").read_text(encoding="utf-8-sig")
            )
            assert meta["build-system"] in [
                {
                    "requires": ["poetry-core>=1.8.0"],
                    "build-backend": "poetry.core.masonry.api",
                },
                {
                    "requires": ["poetry-core>=1.9.0"],
                    "build-backend": "poetry.core.masonry.api",
                },
                {
                    "requires": ["poetry-core>=1.0.0"],
                    "build-backend": "poetry.core.masonry.api",
                },
                {"requires": ["hatchling>=1.25.0"], "build-backend": "hatchling.build"},
            ]
            assert "build" not in meta.get("tool", {}).get("poetry", {})
            assert not meta.get("tool", {}).get("hatch", {}).get("build")
            target = folder / rel
            if value:
                old = target.read_text(encoding="utf8")
                assert old == c["files"][path]
                src = old.splitlines(True)
                (idx,) = [
                    j for j, line in enumerate(src) if line.startswith("__version__ = ")
                ]
                src[idx] = '__version__ = "' + value + '"\n'
                patch.extend(
                    difflib.unified_diff(
                        old.splitlines(True), src, "a/" + path, "b/" + path
                    )
                )
            else:
                assert not target.exists()
                patch.extend(
                    [
                        f"diff --git a/{path} b/{path}\n",
                        "new file mode 100644\n",
                        "index 0000000..e69de29\n",
                    ]
                )
            builds.append((folder, rel, "".join(src) if value else "", path))
        file = patches / (key + ".patch")
        file.write_bytes("".join(patch).encode())
        check = subprocess.run(
            ["git", "-C", root, "apply", "--check", file], capture_output=True
        )
        records[key] = dict(applies=check.returncode == 0, builds={})
        if check.returncode:
            print(key, check.stderr[:160], flush=True)
        for folder, rel, new, path in builds:
            prior = artifacts(folder, "before", rel)
            (folder / rel).write_bytes(new.encode())
            after = artifacts(folder, "after", rel)
            records[key]["builds"][path] = dict(before=prior, after=after)
        (home / "artifacts.json").write_text(json.dumps(records, indent=2))
        print(key, records[key]["applies"], flush=True)


if __name__ == "__main__":
    run(Path(sys.argv[1]))
