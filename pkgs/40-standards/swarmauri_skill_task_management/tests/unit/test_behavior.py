import pytest
from swarmauri_skill_task_management import TaskManagementSkill


@pytest.mark.unit
def test_portable_skill():
    skill = TaskManagementSkill.from_default()
    assert skill.name == "task-management"
    assert skill.instructions and not skill.allowed_tools
    assert "task" in skill.metadata["triggers"]
