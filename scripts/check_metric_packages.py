"""Compile distributable Lean proofs and verify that built distributions include them."""

import argparse
from pathlib import Path
import re
import subprocess
import tarfile
from tempfile import TemporaryDirectory
import zipfile

ROOT = Path(__file__).resolve().parents[1]
LEAN_PROJECT = ROOT / "proofs" / "metrics"
APPROVED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
AUDIT = re.compile(r"depends on axioms:\s*\[([^\]]*)\]")


def proof_files() -> dict[Path, list[Path]]:
    packages = {}
    for package in sorted((ROOT / "pkgs" / "40-standards").glob("swarmauri_metric_*")):
        if not (package / "pyproject.toml").is_file():
            continue
        proofs = sorted((package / package.name / "proofs").glob("*.lean"))
        if not proofs:
            raise ValueError(f"{package.name}: no distributable Lean proof sources")
        packages[package] = proofs
    if not packages:
        raise ValueError("No metric proof packages discovered")
    return packages


def fetch_cache(proofs: list[Path]) -> None:
    imports = {
        module
        for proof in proofs
        for line in proof.read_text(encoding="utf-8").splitlines()
        if line.startswith("import ")
        for module in line.split()[1:]
    }
    subprocess.run(
        ["lake", "exe", "cache", "get", *sorted(imports)], cwd=LEAN_PROJECT, check=True
    )


def check_proof(proof: Path) -> None:
    output = subprocess.run(
        ["lake", "env", "lean", str(proof)],
        cwd=LEAN_PROJECT,
        text=True,
        encoding="utf-8",
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    print(output.stdout, end="", flush=True)
    audits = AUDIT.findall(output.stdout)
    unexpected = {
        axiom.strip()
        for declaration in audits
        for axiom in declaration.split(",")
        if axiom.strip()
    } - APPROVED_AXIOMS
    if output.returncode or unexpected or not audits:
        raise ValueError(f"{proof}: failed proof audit; unexpected axioms {unexpected}")


def check_artifacts(package: Path, proofs: list[Path]) -> None:
    expected = {
        proof.relative_to(package).as_posix(): proof.read_bytes() for proof in proofs
    }
    with TemporaryDirectory() as temporary:
        output = Path(temporary)
        subprocess.run(
            ["uv", "build", str(package), "--out-dir", str(output)],
            cwd=ROOT,
            check=True,
        )
        (wheel,) = output.glob("*.whl")
        (sdist,) = output.glob("*.tar.gz")
        with zipfile.ZipFile(wheel) as archive:
            for path, content in expected.items():
                if archive.read(path) != content:
                    raise ValueError(f"{wheel.name}: {path} differs from source")
        with tarfile.open(sdist) as archive:
            for path, content in expected.items():
                (candidate,) = [
                    item
                    for item in archive.getmembers()
                    if item.name.partition("/")[2] == path
                ]
                stream = archive.extractfile(candidate)
                if stream is None or stream.read() != content:
                    raise ValueError(f"{sdist.name}: {path} differs from source")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch-cache", action="store_true")
    options = parser.parse_args()
    packages = proof_files()
    if options.fetch_cache:
        fetch_cache([proof for proofs in packages.values() for proof in proofs])
    for package, proofs in packages.items():
        for proof in proofs:
            check_proof(proof)
        check_artifacts(package, proofs)


if __name__ == "__main__":
    main()
