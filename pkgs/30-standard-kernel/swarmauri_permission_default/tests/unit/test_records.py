"""Check record boundaries, registration and immutable wire round trips."""

from importlib.metadata import distribution
from pathlib import Path
import runpy
import pytest
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.permissions import (
    PermissionBase,
    AuthorizationDecisionBase,
)
from swarmauri_core.permissions import IPermission, IAuthorizationDecision
from swarmauri_permission_default import (
    Permission,
    AuthorizationDecision,
    __version__,
)

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "leaf,base,contract,group",
    [
        (
            Permission,
            PermissionBase,
            IPermission,
            "swarmauri.permission_records",
        ),
        (
            AuthorizationDecision,
            AuthorizationDecisionBase,
            IAuthorizationDecision,
            "swarmauri.authorization_decisions",
        ),
    ],
)
def test_component_contract(leaf, base, contract, group):
    assert base.__bases__ == (contract, ComponentBase)
    assert leaf.__bases__ == (base,)
    installed = distribution("swarmauri_permission_default")
    assert installed.version == __version__
    (entry,) = installed.entry_points.select(group=group, name=leaf.__name__)
    assert entry.load() is leaf


@pytest.mark.parametrize("example", ["quick_start", "usage"])
def test_example(example):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs" / "readme" / f"{example}.py")
    )


def test_metadata_is_not_authority():
    p = Permission("read", "doc", "acme")
    assert Permission(
        action="read", resource="doc", tenant="acme", name="other"
    ) in {p}
    assert Permission.model_validate_json(p.model_dump_json()) == p
    with pytest.raises(ValueError):
        p.target = "other"
    with pytest.raises(ValueError):
        Permission("read", 123, "acme")
    with pytest.raises(ValueError):
        Permission("", "doc", "acme")
