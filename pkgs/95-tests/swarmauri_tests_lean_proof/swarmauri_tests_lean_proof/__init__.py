"""Pytest assertions for Lean theorem audits and packaged proof sources."""

from hashlib import sha256
import os
from pathlib import Path
import re
import shutil
import subprocess
import tarfile
import tempfile
import zipfile

import pytest


_AUDIT = re.compile(
    r"^'([^']+)' (?:depends on axioms:\s*\[([^\]]*)\]|"
    r"does not depend on any axioms)\s*$",
    re.MULTILINE,
)
_STANDARD_AXIOMS = frozenset({"propext", "Classical.choice", "Quot.sound"})
_PROJECT_FILES = ("lean-toolchain", "lakefile.toml", "lake-manifest.json")


def pytest_addoption(parser):
    group = parser.getgroup("Lean proofs")
    group.addoption(
        "--require-lean", action="store_true", help="Fail if Lake is missing"
    )
    group.addoption(
        "--prepare-lean",
        action="store_true",
        help="Prepare Lake dependencies and Mathlib cache",
    )


def pytest_configure(config):
    config.addinivalue_line(
        "markers",
        "lean_proof: compile Lean proof sources and audit named theorems",
    )


def _run(command: list[str], cwd: Path, *, env=None) -> str:
    result = subprocess.run(
        command,
        cwd=cwd,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        encoding="utf-8",
        errors="replace",
    )
    assert result.returncode == 0, (
        f"{' '.join(command)} failed:\n{result.stdout}"
    )
    return result.stdout


def _assert_axioms(
    output: str, theorems: tuple[str, ...], allowed_axioms: frozenset[str]
):
    audits = {
        theorem: {
            axiom.strip() for axiom in axioms.split(",") if axiom.strip()
        }
        for theorem, axioms in _AUDIT.findall(output)
    }
    assert theorems, "Name at least one theorem to audit"
    missing = sorted(set(theorems) - audits.keys())
    assert not missing, f"Missing Lean audits for {missing}:\n{output}"
    for theorem, axioms in audits.items():
        unexpected = axioms - allowed_axioms | (axioms & {"sorryAx"})
        assert not unexpected, (
            f"{theorem}: unexpected Lean axioms {sorted(unexpected)}"
        )


class LeanProofChecks:
    """Compile proof files and check their distribution contents."""

    def __init__(self, config: pytest.Config):
        self._config = config
        self._prepared: dict[Path, set[str]] = {}

    def compile(
        self,
        project: Path,
        source: Path,
        *,
        theorems: tuple[str, ...],
        allowed_axioms: frozenset[str] = _STANDARD_AXIOMS,
    ) -> None:
        """Compile one file and verify the compiler's named theorem audits."""
        lake = shutil.which("lake")
        if lake is None:
            if self._config.getoption(
                "--require-lean"
            ) or self._config.getoption("--prepare-lean"):
                pytest.fail(
                    "Lake is required. Install the pinned Lean toolchain."
                )
            pytest.skip("Lake is unavailable")
        project = project.resolve()
        source = source.resolve()
        assert source.is_file(), f"Missing Lean source {source}"
        if self._config.getoption("--prepare-lean"):
            self._prepare(lake, project, source)
        output = _run([lake, "env", "lean", str(source)], project)
        _assert_axioms(output, theorems, allowed_axioms)

    def _prepare(self, lake: str, project: Path, source: Path) -> None:
        if project not in self._prepared:
            _run(
                [lake, "update"],
                project,
                env={**os.environ, "MATHLIB_NO_CACHE_ON_UPDATE": "1"},
            )
            self._prepared[project] = set()
        imports = {
            module
            for line in source.read_text(encoding="utf-8").splitlines()
            if line.startswith("import Mathlib")
            for module in line.split()[1:]
            if module == "Mathlib" or module.startswith("Mathlib.")
        }
        pending = imports - self._prepared[project]
        if pending:
            _run([lake, "exe", "cache", "get", *sorted(pending)], project)
            self._prepared[project].update(pending)

    def assert_distributions(
        self, package: Path, sources: tuple[Path, ...], output: Path
    ) -> None:
        """Build a wheel and source distribution and compare proof bytes."""
        package = package.resolve()
        output = output.resolve()
        assert sources, "Supply at least one proof source"
        expected = {
            source.resolve()
            .relative_to(package)
            .as_posix(): source.read_bytes()
            for source in sources
        }
        _run(["uv", "build", "--out-dir", str(output)], package)
        (wheel,) = output.glob("*.whl")
        (sdist,) = output.glob("*.tar.gz")
        with zipfile.ZipFile(wheel) as archive:
            for path, source in expected.items():
                assert path in archive.namelist(), (
                    f"{wheel.name}: missing {path}"
                )
                assert archive.read(path) == source, (
                    f"{wheel.name}: {path} differs from source"
                )
        with tarfile.open(sdist) as archive:
            members = {
                member.name.partition("/")[2]: member
                for member in archive.getmembers()
                if member.isfile()
            }
            for path, source in expected.items():
                assert path in members, f"{sdist.name}: missing {path}"
                stream = archive.extractfile(members[path])
                assert stream is not None, f"{sdist.name}: unreadable {path}"
                with stream:
                    assert stream.read() == source, (
                        f"{sdist.name}: {path} differs from source"
                    )


@pytest.fixture(scope="session")
def lean_project(pytestconfig) -> Path:
    """Make the pinned, packaged Lake project available in pytest's cache."""
    source = Path(__file__).with_name("lean")
    files = {name: (source / name).read_bytes() for name in _PROJECT_FILES}
    revision = sha256(b"\0".join(files.values())).hexdigest()[:16]
    cache_name = f"swarmauri-lean-{revision}"
    if os.name == "nt":
        # Keep Lean dependency paths below the Windows path limit.
        cache = Path(os.environ.get("LOCALAPPDATA", tempfile.gettempdir()))
        project = cache / cache_name
        project.mkdir(parents=True, exist_ok=True)
    else:
        project = pytestconfig.cache.mkdir(cache_name)
    for name, content in files.items():
        target = project / name
        if not target.exists() or target.read_bytes() != content:
            target.write_bytes(content)
    return project


@pytest.fixture(scope="session")
def lean_proof(pytestconfig):
    """Provide shared Lean proof and artifact assertions."""
    return LeanProofChecks(pytestconfig)
