"""Build candidate wheels and test each package in a separate environment."""

import json
import os
from pathlib import Path
import subprocess
import sys

MEMBERS = (
    "transport_httpx",
    "execution_default",
    "taskmanager_default",
    "taskstore_sqlite",
    "permission_explicit",
    "delegation_attenuating",
    "grantstore_sqlite",
    "invoker_default",
    "workflow_documentassistant",
    "workflow_delegatedresearch",
)


def run(*args, **kwargs):
    subprocess.run([str(arg) for arg in args], check=True, **kwargs)


def main():
    root = Path(__file__).resolve().parents[1]
    output = (
        root / ".venv-compat" / f"{sys.version_info.major}.{sys.version_info.minor}"
    )
    output.mkdir(parents=True, exist_ok=True)
    for member in MEMBERS:
        name = f"swarmauri_{member}"
        (path,) = (root / "pkgs").glob(f"[0-9][0-9]-*/{name}")
        environment = output / name
        # Resolve each candidate and its SDK dependencies from the same checkout.
        # Non-editable installs exercise built wheels, including the test plugins.
        run(
            "uv",
            "sync",
            "--directory",
            root / "pkgs",
            "--package",
            name,
            "--no-editable",
            "--python",
            sys.executable,
            env={**os.environ, "UV_PROJECT_ENVIRONMENT": str(environment)},
        )
        binaries = environment / ("Scripts" if sys.platform == "win32" else "bin")
        python = binaries / ("python.exe" if sys.platform == "win32" else "python")
        run("uv", "pip", "check", "--python", python)
        run(
            python,
            "-I",
            "-c",
            f"import {name},sys; from pathlib import Path; "
            f"assert Path({name}.__file__).is_relative_to(Path(sys.prefix))",
        )
        run(
            python,
            "-I",
            "-m",
            "pytest",
            "--import-mode=importlib",
            "-c",
            path / "pyproject.toml",
            "-q",
            path / "tests",
            cwd=output,
        )
    for demo in ("document_assistant", "delegated_research"):
        project = root / "pkgs" / "90-demos" / f"swarmauri_demo_{demo}"
        command = "demo-" + demo.replace("_", "-")
        result = json.loads(
            subprocess.check_output(
                [
                    "uv",
                    "run",
                    "--directory",
                    project,
                    "--locked",
                    "--no-editable",
                    "--python",
                    sys.executable,
                    command,
                ],
                env={**os.environ, "UV_PROJECT_ENVIRONMENT": str(output / command)},
                text=True,
            )
        )
        assert result["execution"]["status"] == "completed"
        if demo == "delegated_research":
            assert [entry["remaining_depth"] for entry in result["trace"]] == [2, 1, 0]


if __name__ == "__main__":
    main()
