import pytest
from swarmauri_skill_delegation import DelegationSkill


@pytest.mark.unit
def test_portable_skill():
    skill = DelegationSkill.from_default()
    assert skill.name == "delegation"
    assert skill.instructions and not skill.allowed_tools
    assert "delegate" in skill.metadata["triggers"]
