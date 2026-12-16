import pytest
from swarmauri_skill_agent_coordination import AgentCoordinationSkill


@pytest.mark.unit
def test_portable_skill():
    skill = AgentCoordinationSkill.from_default()
    assert skill.name == "agent-coordination"
    assert skill.instructions and not skill.allowed_tools
    assert "coordinate" in skill.metadata["triggers"]
