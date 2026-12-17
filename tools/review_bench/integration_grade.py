"""Reuse historical equivalence rules and extend read-back to relocated sources."""

import posixpath
import re
import tomllib
from history_grade import grade, normalize, writeback, verify as original


def verify(case, answer, folder):
    if case["kind"] != "sources":
        return original(case, answer, folder)
    result = grade(case, answer)
    if not result[1]:
        return result
    path = case["scope"]
    files = case["files"]
    text = files[path]
    expected = tomllib.loads(text)
    for k, v in answer.items():
        name, value = normalize("sources", k, v)
        binding = expected["tool"]["uv"]["sources"][name]
        binding.pop("workspace", None)
        binding["path"] = value
        flags = ", editable = true" if binding.get("editable") else ""
        text, count = re.subn(
            "^" + re.escape(name) + r"\s*=\s*\{[^}\n]*\}$",
            f'{name} = {{ path = "{value}"{flags} }}',
            text,
            flags=re.M,
        )
        assert count == 1
    actual = tomllib.loads(writeback(folder, path, text))
    assert actual == expected
    for name, spec in actual["tool"]["uv"]["sources"].items():
        dest = posixpath.normpath(
            posixpath.join(posixpath.dirname(path), spec["path"], "pyproject.toml")
        )
        assert tomllib.loads(files[dest])["project"]["name"].replace("-", "_") == name
    return result
