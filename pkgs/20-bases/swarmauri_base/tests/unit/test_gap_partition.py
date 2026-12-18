from itertools import product

import pytest

from swarmauri_base.knowledge_archives.observations import gaps


@pytest.mark.unit
def test_gap_partition():
    for states in product((True, False, None), repeat=3):
        result = gaps([{"x": state} for state in states])
        active = {
            kind
            for kind in ("unknown", "knowledge", "reconciliation")
            if "x" in result[kind]
        }
        if states[-1] is True:
            assert not active
        elif states[-1] is None:
            assert active == {"unknown"}
        elif True in states:
            assert active == {"reconciliation"}
        elif None in states:
            assert active == {"unknown"}
        else:
            assert active == {"knowledge"}
