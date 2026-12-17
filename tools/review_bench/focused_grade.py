"""Read back historical registry bindings and explicitly editable sources."""

import ast
import json
import posixpath
import re
import tomllib
from focused_cases import OLD_REG
from history_grade import grade, mapping, normalize, verify as previous, writeback


def verify(case, answer, folder):
    if case["kind"] == "imports":
        return previous(case, answer, folder)
    result = grade(case, answer)
    if not result[1]:
        return result
    edits = dict(normalize(case["kind"], k, v) for k, v in answer.items())
    files = case["files"]
    if case["kind"] == "facade":
        text = files[OLD_REG]
        node = mapping(text)
        original = ast.literal_eval(node)
        expected = original | edits
        lines = text.splitlines(keepends=True)
        lines[node.lineno - 1 : node.end_lineno] = [
            lines[node.lineno - 1][: node.col_offset]
            + json.dumps(expected, indent=8)
            + "\n"
        ]
        actual = ast.literal_eval(mapping(writeback(folder, OLD_REG, "".join(lines))))
        assert actual == expected
        for name, text in files.items():
            if name.endswith("/pyproject.toml"):
                for group, entries in tomllib.loads(text)["project"][
                    "entry-points"
                ].items():
                    if group.startswith("swarmauri."):
                        for symbol, target in entries.items():
                            module, attr = target.split(":")
                            assert actual[group + "." + symbol] == module + "." + attr
                            assert (
                                attr
                                in files[
                                    posixpath.join(
                                        posixpath.dirname(name), module, "__init__.py"
                                    )
                                ]
                            )
    else:
        path = case["scope"]
        text = files[path]
        expected = tomllib.loads(text)
        for key, value in edits.items():
            expected["tool"]["uv"]["sources"][key] = {"path": value, "editable": True}
            text, count = re.subn(
                "^" + re.escape(key) + r"\s*=\s*\{[^}\n]*\}$",
                f'{key} = {{ path = "{value}", editable = true }}',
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
            assert (
                tomllib.loads(files[dest])["project"]["name"].replace("-", "_") == name
            )
    return result
