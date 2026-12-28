"""Verify record ownership, registration, and public payloads."""

from importlib.metadata import distribution
from pathlib import Path
import runpy
import inspect

import pytest
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_core.invocations import (
    IInvocationContext,
    IEdgeAuthorizationBinding,
    IInvocationRequest,
    IInvocationResult,
)
from swarmauri_base.invocations import (
    InvocationContextBase,
    EdgeAuthorizationBindingBase,
    InvocationRequestBase,
    InvocationResultBase,
)
from swarmauri_invocationrecords_default import (
    InvocationContext,
    EdgeAuthorizationBinding,
    InvocationRequest,
    InvocationResult,
)

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "leaf,base,contract,group",
    [
        (
            InvocationContext,
            InvocationContextBase,
            IInvocationContext,
            "swarmauri.invocation_contexts",
        ),
        (
            EdgeAuthorizationBinding,
            EdgeAuthorizationBindingBase,
            IEdgeAuthorizationBinding,
            "swarmauri.edge_authorization_bindings",
        ),
        (
            InvocationRequest,
            InvocationRequestBase,
            IInvocationRequest,
            "swarmauri.invocation_requests",
        ),
        (
            InvocationResult,
            InvocationResultBase,
            IInvocationResult,
            "swarmauri.invocation_results",
        ),
    ],
)
def test_ownership(leaf, base, contract, group):
    assert inspect.isabstract(contract)
    assert base.__bases__ == (contract, ComponentBase)
    assert leaf.__bases__ == (base,)
    (entry,) = distribution(
        "swarmauri_invocationrecords_default"
    ).entry_points.select(group=group, name=leaf.__name__)
    assert entry.load() is leaf


@pytest.mark.parametrize("name", ["quick_start", "usage"])
def test_examples(name):
    item = runpy.run_path(
        str(Path(__file__).parents[2] / "docs" / "readme" / (name + ".py"))
    )["item"]
    assert item == item.revised()
    assert "type" not in item.to_payload()
    with pytest.raises(ValueError):
        item.type = "changed"
