"""Check record boundaries, registration and immutable wire round trips."""

from importlib.metadata import distribution
from pathlib import Path
import runpy
import pytest
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.delegation import GrantBase, DelegatedCredentialBase
from swarmauri_core.delegation import IGrant, IDelegatedCredential
from swarmauri_delegationrecords_default import (
    Grant,
    DelegatedCredential,
    __version__,
)

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "leaf,base,contract,group",
    [
        (Grant, GrantBase, IGrant, "swarmauri.grants"),
        (
            DelegatedCredential,
            DelegatedCredentialBase,
            IDelegatedCredential,
            "swarmauri.delegated_credentials",
        ),
    ],
)
def test_component_contract(leaf, base, contract, group):
    assert base.__bases__ == (contract, ComponentBase)
    assert leaf.__bases__ == (base,)
    installed = distribution("swarmauri_delegationrecords_default")
    assert installed.version == __version__
    (entry,) = installed.entry_points.select(group=group, name=leaf.__name__)
    assert entry.load() is leaf


@pytest.mark.parametrize("example", ["quick_start", "usage"])
def test_example(example):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs" / "readme" / f"{example}.py")
    )


def test_ancestry_values():
    from swarmauri_permission_default import Permission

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
