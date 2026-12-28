import pytest

from swarmauri_base.permissions import Permission

pytestmark = pytest.mark.unit


def test_metadata_is_not_authority():
    p = Permission("read", "doc", "acme")
    assert Permission(action="read", resource="doc", tenant="acme") in {p}
    assert Permission.model_validate_json(p.model_dump_json()) == p
    with pytest.raises(ValueError):
        p.target = "other"
    with pytest.raises(ValueError):
        Permission("read", 123, "acme")
    with pytest.raises(ValueError):
        Permission("", "doc", "acme")


def test_permission_rejects_ambiguous_scope_and_metadata():
    for extra in (
        {"target": "other"},
        {"name": "other"},
        {"type": "Permission"},
    ):
        with pytest.raises(ValueError):
            Permission(action="read", resource="doc", tenant="acme", **extra)
