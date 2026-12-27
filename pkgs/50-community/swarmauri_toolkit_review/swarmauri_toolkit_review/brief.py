"""Compact, advisory proposals with independent source checks."""

from collections import defaultdict


def brief(report):
    """Combine supported leads and retain evidence."""
    if report["route"] != "review":
        return None
    edits = {}
    lines = defaultdict(list)
    evidence = set()
    kinds = set()
    for item in report["leads"]:
        kind = item["kind"]
        expected = item["expected"]
        path = item["path"]
        if kind == "missing_mapping":
            key, value = next(iter(expected.items()))
            kinds.add("registry")
        elif kind == "registry_target" and "key" in item:
            key, value = item["key"], expected
            kinds.add("registry")
        elif (
            kind == "consumer_import"
            and len(expected) == 1
            and "alias" in item
        ):
            key, value = path, expected[0]
            kinds.add("import")
        elif kind == "dependency_source":
            key, value = item["dependency"], expected
            kinds.add("source")
        else:
            return None
        if key in edits and edits[key] != value:
            return None
        edits[key] = value
        lines[path].append(item["line"])
        if item.get("evidence"):
            evidence.add(item["evidence"])
    if len(kinds) != 1 or (len(lines) > 1 and "import" not in kinds):
        return None
    return dict(
        proposed=edits,
        sites={p: sorted(set(rows)) for p, rows in lines.items()},
        references=sorted(evidence),
    )
