import pytest
from swarmauri_skill_human_interaction import HumanInteractionSkill


@pytest.mark.unit
def test_portable_skill():
    skill = HumanInteractionSkill.from_default()
    assert skill.name == "human-interaction"
    assert skill.instructions and not skill.allowed_tools
    assert "ask" in skill.metadata["triggers"]
