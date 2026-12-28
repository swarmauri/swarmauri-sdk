import pytest
from swarmauri_skill_task_decomposition import TaskDecompositionSkill


@pytest.mark.unit
def test_portable_skill():
    skill = TaskDecompositionSkill.from_default()
    assert skill.name == "task-decomposition"
    assert skill.instructions and not skill.allowed_tools
    assert "decompose" in skill.metadata["triggers"]
