import json
from importlib.metadata import distribution

import pytest

from swarmauri_vectorstore_workspace.cli import main


@pytest.fixture
def run(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)

    def invoke(*args):
        main(["--db", "index.sqlite", *args])
        return capsys.readouterr().out

    return invoke


def test_installed_command():
    dist = distribution("swarmauri_vectorstore_workspace")
    (entry,) = dist.entry_points.select(
        group="console_scripts", name="workspace-vectorstore"
    )
    assert entry.load() is main


def test_rank_scope_replace_remove(run, tmp_path):
    source = tmp_path / "docs"
    source.mkdir()
    file = source / "notes.txt"
    file.write_text("draft\n" * 40 + "needle", encoding="utf-8")
    (tmp_path / "other").write_text("unrelated", encoding="utf-8")
    run("index", "docs/notes.txt", "other")
    (hit,) = json.loads(run("search", "needle", "--top-k", "1", "--json"))
    assert hit["content"] == "needle"
    assert hit["path"] == "docs/notes.txt"
    assert hit["start_line"] == hit["end_line"] == 41
    file.write_text("updated", encoding="utf-8")
    run("index", "docs/notes.txt")
    (new,) = json.loads(run("search", "updated", "--path", "docs", "--json"))
    assert hit["revision"] != new["revision"]
    assert run("search", "updated", "--top-k", "1").strip() == (
        "docs/notes.txt:1-1  updated"
    )
    run("remove", "docs/notes.txt")
    assert file.exists()
    assert run("search", "updated", "--path", "docs", "--json").strip() == "[]"


def test_package_metadata_only(run, tmp_path):
    (tmp_path / "pyproject.toml").write_text(
        '[tool.uv.workspace]\nmembers=["a", "b"]\n', encoding="utf-8"
    )
    for name, keyword in [("a", "onions"), ("b", "retrieval")]:
        folder = tmp_path / name
        folder.mkdir()
        (folder / "pyproject.toml").write_text(
            f'[project]\nname="{name}"\nversion="1.0"\nkeywords=["{keyword}"]\n'
            '[tool.private]\nmarker="excluded"\n',
            encoding="utf-8",
        )
    run("index-packages", "pyproject.toml")
    (hit,) = json.loads(run("search", "retrieval", "--top-k", "1", "--json"))
    assert hit["path"] == "b/pyproject.toml"
    assert "excluded" not in hit["content"]


@pytest.mark.parametrize("bad", ["../outside", "bad.bin", "large", "missing"])
def test_failed_batch_rolls_back(run, tmp_path, bad):
    path = tmp_path / "file"
    path.write_text("before", encoding="utf-8")
    run("index", "file")
    path.write_text("after", encoding="utf-8")
    (tmp_path / "bad.bin").write_bytes(b"\x00")
    (tmp_path / "large").write_bytes(b"x" * (1024 * 1024 + 1))
    with pytest.raises(SystemExit) as error:
        run("index", "file", bad)
    assert error.value.code == 2
    assert (
        json.loads(run("search", "before", "--json"))[0]["content"] == "before"
    )


def test_search_never_creates_database(run, tmp_path):
    with pytest.raises(SystemExit):
        run("search", "test")
    assert not (tmp_path / "index.sqlite").exists()


@pytest.mark.parametrize(
    "query,k", [(" ", "1"), ("query", "0"), ("query", "101")]
)
def test_query_bounds(run, tmp_path, query, k):
    (tmp_path / "file").write_text("query", encoding="utf-8")
    run("index", "file")
    with pytest.raises(SystemExit) as error:
        run("search", query, "--top-k", k)
    assert error.value.code == 2


def test_reject_excessive_lines(run, tmp_path):
    (tmp_path / "notes").write_bytes(b"x\n" * 40961)
    with pytest.raises(SystemExit):
        run("index", "notes")


def test_terminal_output_is_safe(run, tmp_path):
    (tmp_path / "notes").write_bytes(b"word\x1b[31m")
    run("index", "notes")
    assert "\x1b" not in run("search", "word")
    assert (
        json.loads(run("search", "word", "--json"))[0]["content"]
        == "word\x1b[31m"
    )


def test_invalid_package_rolls_back(run, tmp_path):
    (tmp_path / "pyproject.toml").write_bytes(
        b'[tool.uv.workspace]\nmembers=["one","two"]'
    )
    for name in ("one", "two"):
        folder = tmp_path / name
        folder.mkdir()
        (folder / "pyproject.toml").write_bytes(
            b'[project]\nname="one"' if name == "one" else b"[project]"
        )
    (tmp_path / "file").write_bytes(b"earlier")
    run("index", "file")
    with pytest.raises(SystemExit):
        run("index-packages", "pyproject.toml")
    assert run("search", "one", "--path", "one", "--json").strip() == "[]"
