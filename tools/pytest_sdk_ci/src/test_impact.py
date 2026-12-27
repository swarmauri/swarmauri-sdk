"""Exercise the reporting-only analyzer with real Git revisions."""

from pathlib import Path
import subprocess

import pytest
import yaml

from scripts.impact import analyze, inspect_source, summary


def commit(files):
    for name, content in files.items():
        path = Path(name)
        if content is None:
            path.unlink()
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
    subprocess.run(["git", "add", "."], check=True)
    subprocess.run(
        [
            "git",
            "-c",
            "user.email=test@example.org",
            "-c",
            "user.name=Test",
            "-c",
            "commit.gpgsign=false",
            "commit",
            "-qm",
            "fixture",
        ],
        check=True,
    )


API = "pkgs/10/core/src/core/api.py"
SOURCE = "class Store:\n    def put(self): pass\n\nclass Other: pass\n"


@pytest.fixture
def repo(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    subprocess.run(["git", "init", "-q"], check=True)
    members = [
        "10/core",
        "20/base",
        "40/plugin",
        "40/unrelated",
        "40/consumer",
        "40/runtime",
    ]
    commit(
        {
            "index.toml": "".join(
                f'[[packages]]\npath="pkgs/{m}"\nlayer="{m[:2]}"\n' for m in members
            ),
            API: SOURCE,
            "pkgs/10/core/src/core/__init__.py": "from .api import Store as Public\n",
            "pkgs/20/base/base/model.py": "from core import Public as Parent\nclass Base(Parent): pass\n",
            "pkgs/40/plugin/plugin/store.py": "from base.model import Base\nclass Concrete(Base):\n    def put(self): pass\n",
            "pkgs/40/unrelated/other.py": "from core.api import Other\n",
            "pkgs/40/consumer/tests/test_usage.py": "import core.api as api\ndef use(x: api.Store): x.put()\n",
            "pkgs/40/runtime/dynamic.py": "import importlib\nimportlib.import_module('core.api')\nraise RuntimeError()",
        }
    )


def test_symbol_vs_module(repo):
    commit({API: SOURCE.replace("self", "self, value")})
    result = analyze("HEAD^", "HEAD")
    assert result["direct"] == ["10/core"]
    assert result["changed_symbols"] == {"core.api.Store.put": "modified"}
    assert set(result["additional"]) == {
        "20/base",
        "40/plugin",
        "40/unrelated",
        "40/consumer",
        "40/runtime",
    }
    assert "40/unrelated" in result["modules"]
    assert "40/unrelated" not in result["symbols"]
    assert "40/runtime" not in result["symbols"]
    path = result["symbols"]["40/plugin"]["path"]
    assert path[0]["from"] == "core.api.Store.put"
    assert path[-1]["kind"] == "inherits"
    assert result["symbols"]["40/consumer"]["path"][0]["to"].endswith(".use")
    assert "report only" in summary(result)


def test_deleted_module_keeps_previous_consumers(repo):
    commit({API: None})
    result = analyze("HEAD^", "HEAD")
    assert result["changed_symbols"]["core.api.Store"] == "removed"
    assert "40/plugin" in result["symbols"]


def test_comments_keep_direct_selection(repo):
    commit({API: SOURCE + "# comment\n"})
    result = analyze("HEAD^", "HEAD")
    assert result["direct"] == ["10/core"]
    assert not result["changed_symbols"]
    assert not result["symbols"]


def test_metadata_and_docs(repo):
    commit({"pkgs/20/base/pyproject.toml": "", "pkgs/10/core/README.md": "docs"})
    result = analyze("HEAD^", "HEAD")
    assert result["direct"] == ["20/base"]
    assert result["unmodeled_files"] == ["pkgs/20/base/pyproject.toml"]
    assert result["additional"] == []


def test_override_and_dynamic_uncertainty():
    facts = inspect_source(
        b"from a import B as Parent\nclass C(Parent):\n def f(self): __import__(self.mod)",
        "c",
        False,
        False,
    )
    assert ("a.B.f", "c.C.f", "overrides", 3) in facts.edges
    assert "dynamic import" in facts.warnings
    assert inspect_source(b"def (", "broken", False, True).warnings


def test_job_is_advisory_and_separate():
    workflow = (
        Path(__file__).resolve().parents[3]
        / ".github/workflows/pr-change-validation.yml"
    )
    jobs = yaml.load(workflow.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)[
        "jobs"
    ]
    report = jobs["impact-report"]
    assert report["continue-on-error"] == "true"
    assert report["permissions"] == {"contents": "read"}
    assert report["runs-on"] == "ubuntu-latest"
    assert jobs["detect-changed-files"]["needs"] == "branch-checks"
    assert all("impact-report" not in job.get("needs", []) for job in jobs.values())
    assert any("scripts.impact" in step.get("run", "") for step in report["steps"])


def test_initializer_and_cycle(repo):
    commit(
        {
            "pkgs/10/core/src/core/__init__.py": "from .api import Store as Public\nimport base.model\n"
        }
    )
    report = analyze("HEAD^", "HEAD")
    assert "40/unrelated" in report["module_only"]
    assert report["modules"]["40/unrelated"]["path"][0]["kind"] == "initializes"


def test_function_alias_and_removal(repo):
    commit(
        {
            API: SOURCE + "def convert(): return 1\n",
            "pkgs/40/plugin/plugin/store.py": "from core.api import convert as transform\ndef use(): return transform()\n",
        }
    )
    commit({API: SOURCE, "pkgs/40/plugin/plugin/store.py": "def use(): return 0\n"})
    result = analyze("HEAD^", "HEAD")
    assert result["changed_symbols"]["core.api.convert"] == "removed"
    assert "40/unrelated" in result["module_only"]
    assert "40/unrelated" not in result["symbols"]
