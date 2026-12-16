import pytest
from swarmauri_skill_execution_monitoring import ExecutionMonitoringSkill


@pytest.mark.unit
def test_portable_skill():
    skill = ExecutionMonitoringSkill.from_default()
    assert skill.name == "execution-monitoring"
    assert skill.instructions and not skill.allowed_tools
    assert "monitor" in skill.metadata["triggers"]
