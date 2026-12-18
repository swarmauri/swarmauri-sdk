"""Validate aligned evidence while preserving unknown coordinates."""

from collections.abc import Mapping


def aligned(rows):
    rows = tuple(rows)
    if not rows:
        raise ValueError("Empty history")
    for row in rows:
        if (
            not isinstance(row, Mapping)
            or not row
            or row.keys() != rows[0].keys()
        ):
            raise ValueError("Unaligned observations")
        if any(
            not isinstance(k, str)
            or not k.strip()
            or (v is not None and type(v) is not bool)
            for k, v in row.items()
        ):
            raise ValueError("Expected named Boolean or unknown observations")
    return rows


def passed(row):
    return {k for k, v in row.items() if v is True}


def gaps(history):
    rows = aligned(history)
    known = set().union(*(passed(row) for row in rows))
    failed = {k for k, v in rows[-1].items() if v is False}
    return dict(
        demonstrated=known,
        knowledge={k for k in failed if all(row[k] is False for row in rows)},
        reconciliation=failed & known,
        unknown={k for k, v in rows[-1].items() if v is None}
        | {k for k in failed - known if any(row[k] is None for row in rows)},
    )
