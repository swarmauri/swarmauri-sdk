import pytest
from swarmauri_intentresolver_rule import RuleIntentResolver


@pytest.mark.unit
async def test_conflicting_routes_require_clarification():
    resolver = RuleIntentResolver(routes={"SHOW": "read", "show": "preview"})
    assert (await resolver.resolve(" Show ")).operation is None
