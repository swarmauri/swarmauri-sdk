import io
from pathlib import Path
from types import SimpleNamespace
import tarfile
import zipfile

import pytest
import swarmauri_tests_lean_proof as plugin


def test_compile_audits_named_theorems(monkeypatch, lean_proof, tmp_path):
    source = tmp_path / "Proof.lean"
    source.write_text("theorem test : True := trivial", encoding="utf-8")
    monkeypatch.setattr(plugin.shutil, "which", lambda executable: executable)
    monkeypatch.setattr(
        plugin,
        "_run",
        lambda *args, **kwargs: "'test' does not depend on any axioms\n",
    )
    lean_proof.compile(tmp_path, source, theorems=("test",))
    with pytest.raises(AssertionError, match="Missing Lean audits.*different"):
        lean_proof.compile(tmp_path, source, theorems=("test", "different"))


@pytest.mark.parametrize("axiom", ["sorryAx", "untrusted_axiom"])
def test_compile_rejects_unexpected_axioms(
    monkeypatch, lean_proof, tmp_path, axiom
):
    source = tmp_path / "Proof.lean"
    source.touch()
    monkeypatch.setattr(plugin.shutil, "which", lambda executable: executable)
    monkeypatch.setattr(
        plugin,
        "_run",
        lambda *args, **kwargs: f"'test' depends on axioms: [{axiom}]\n",
    )
    with pytest.raises(AssertionError, match=axiom):
        lean_proof.compile(tmp_path, source, theorems=("test",))


@pytest.mark.parametrize(
    ("required", "outcome"),
    [(False, pytest.skip.Exception), (True, pytest.fail.Exception)],
)
def test_missing_lake_policy(monkeypatch, tmp_path, required, outcome):
    monkeypatch.setattr(plugin.shutil, "which", lambda _: None)
    checks = plugin.LeanProofChecks(
        SimpleNamespace(
            getoption=lambda name: name == "--require-lean" and required
        )
    )
    with pytest.raises(outcome, match="Lake"):
        checks.compile(tmp_path, tmp_path / "Proof.lean", theorems=("test",))


def test_artifact_source_bytes(monkeypatch, lean_proof, tmp_path):
    package = tmp_path / "package"
    package.mkdir()
    source = package / "Metric.lean"
    source.write_bytes(b"original")
    output = tmp_path / "dist"
    output.mkdir()
    monkeypatch.setattr(plugin, "_run", lambda *args, **kwargs: "")
    wheel = output / "package.whl"
    with zipfile.ZipFile(wheel, "w") as archive:
        archive.writestr(source.name, source.read_bytes())
    sdist = output / "package.tar.gz"
    with tarfile.open(sdist, "w:gz") as archive:
        content = source.read_bytes()
        member = tarfile.TarInfo(f"package/{source.name}")
        member.size = len(content)
        archive.addfile(member, io.BytesIO(content))
    lean_proof.assert_distributions(package, (source,), output)

    with zipfile.ZipFile(wheel, "w") as archive:
        archive.writestr(source.name, b"modified")
    with pytest.raises(AssertionError, match="differs from source"):
        lean_proof.assert_distributions(package, (source,), output)

    with zipfile.ZipFile(wheel, "w"):
        pass
    with pytest.raises(AssertionError, match="missing Metric.lean"):
        lean_proof.assert_distributions(package, (source,), output)


def test_lean_project_materializes_packaged_pins(lean_project):
    bundled = Path(plugin.__file__).with_name("lean")
    assert lean_project != bundled
    for name in ("lean-toolchain", "lakefile.toml", "lake-manifest.json"):
        assert (lean_project / name).read_bytes() == (
            bundled / name
        ).read_bytes()
