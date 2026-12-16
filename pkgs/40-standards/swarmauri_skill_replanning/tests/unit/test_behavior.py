import pytest
from swarmauri_skill_replanning import ReplanningSkill


@pytest.mark.unit
def test_portable_skill():
    skill = ReplanningSkill.from_default()
    assert skill.name == "replanning"
    assert skill.instructions and not skill.allowed_tools
    assert "replan" in skill.metadata["triggers"]
