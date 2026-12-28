import pytest

from swarmauri_base.delegation import DelegatedCredential, Grant

pytestmark = pytest.mark.unit


def test_ancestry_values():
    from swarmauri_base.permissions import Permission

    grant = Grant(
        "g",
        "t",
        "a",
        "b",
        "acme",
        (Permission("read", "doc", "acme"),),
        100,
        1,
    )
    for change in ({"tenant": "other"}, {"remaining_depth": -1}):
        with pytest.raises(ValueError):
            grant.revised(**change)
    cred = DelegatedCredential(grant, "private-value")
    assert "private-value" not in repr(cred)
    assert (
        DelegatedCredential.model_validate_json(cred.model_dump_json()) == cred
    )
