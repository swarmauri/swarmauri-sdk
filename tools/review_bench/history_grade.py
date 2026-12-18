"""Precommitted semantic edit grammar and independent read-back verification."""

import ast
import json
import posixpath
import re
import tomllib
from pathlib import Path
from cases import REG


def unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("duplicate object key")
    return dict(pairs)


def parse(message):
    try:
        return json.loads(
            message.strip()
            .removeprefix("\x60\x60\x60json")
            .removesuffix("\x60\x60\x60"),
            object_pairs_hook=unique,
        )
    except ValueError:
        return None


def normalize(kind, key, value):
    if not isinstance(value, str):
        return key, None
    key = key.strip()
    value = value.strip()
    if kind == "facade":
        return key, value.replace(":", ".", 1)
    if kind == "imports":
        key = posixpath.normpath(key.replace("\\", "/"))
    else:
        value = posixpath.normpath(value.replace("\\", "/"))
    return key, value


def grade(case, answer):
    if not isinstance(answer, dict):
        return False, False, 1
    matched = set()
    errors = 0
    for k, v in answer.items():
        key, value = normalize(case["kind"], k, v)
        if key not in matched and key in case["gold"] and case["gold"][key] == value:
            matched.add(key)
        else:
            errors += 1
    complete = not errors and matched == set(case["gold"])
    return bool(matched) or complete, complete, errors


def mapping(src):
    tree = ast.parse(src)
    return next(
        n.value
        for n in ast.walk(tree)
        if isinstance(n, ast.AnnAssign)
        and getattr(n.target, "id", None) == "FIRST_CLASS_REGISTRY"
    )


def writeback(folder, path, text):
    file = folder / path
    file.write_bytes(text.encode())
    return file.read_text(encoding="utf-8")


def verify(case, answer, folder):
    result = grade(case, answer)
    if not result[1]:
        return result
    edits = dict(normalize(case["kind"], k, v) for k, v in answer.items())
    files = case["files"]
    if case["kind"] == "facade":
        src = files[REG]
        node = mapping(src)
        old = ast.literal_eval(node)
        expected = old | edits
        lines = src.splitlines(keepends=True)
        lines[node.lineno - 1 : node.end_lineno] = [
            lines[node.lineno - 1][: node.col_offset]
            + json.dumps(expected, indent=8)
            + "\n"
        ]
        actual = ast.literal_eval(mapping(writeback(folder, REG, "".join(lines))))
        assert actual == expected
        for path, text in files.items():
            if path.endswith("/pyproject.toml"):
                for group, items in tomllib.loads(text)["project"][
                    "entry-points"
                ].items():
                    if group.startswith("swarmauri."):
                        for name, target in items.items():
                            module, symbol = target.split(":")
                            assert actual[group + "." + name] == module + "." + symbol
                            assert (
                                symbol
                                in files[
                                    str(Path(path).parent.as_posix())
                                    + "/"
                                    + module
                                    + "/__init__.py"
                                ]
                            )
    elif case["kind"] == "imports":
        for path, module in edits.items():
            symbol = case["scope"]
            text = files[path]
            tree = ast.parse(text)
            matches = [
                n
                for n in ast.walk(tree)
                if isinstance(n, ast.ImportFrom)
                and str(n.module).startswith("swarmauri_standard.")
                and any(a.name == symbol for a in n.names)
            ]
            assert len(matches) == 1 and len(matches[0].names) == 1
            node = matches[0]
            lines = text.splitlines(keepends=True)
            lines[node.lineno - 1] = lines[node.lineno - 1].replace(
                node.module, module, 1
            )
            node.module = module
            actual = writeback(folder, path, "".join(lines))
            assert ast.dump(ast.parse(actual)) == ast.dump(tree)
            init = next(
                s for p, s in files.items() if p.endswith("/" + module + "/__init__.py")
            )
            assert symbol in init
    else:
        path = case["scope"]
        text = files[path]
        expected = tomllib.loads(text)
        for key, value in edits.items():
            dest = posixpath.normpath(
                posixpath.join(posixpath.dirname(path), value, "pyproject.toml")
            )
            assert tomllib.loads(files[dest])["project"]["name"] == key
            expected["tool"]["uv"]["sources"][key] = {"path": value, "editable": True}
            text, count = re.subn(
                "^" + re.escape(key) + r" = \{ workspace = true \}$",
                f'{key} = {{ path = "{value}", editable = true }}',
                text,
                flags=re.M,
            )
            assert count == 1
        assert tomllib.loads(writeback(folder, path, text)) == expected
    return result
