from swarmauri_skill_execution_monitoring import ExecutionMonitoringSkill

skill = ExecutionMonitoringSkill.from_default()
print(skill.instructions)
print(skill.metadata["triggers"])
