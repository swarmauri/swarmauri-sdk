from swarmauri_skill_task_management import TaskManagementSkill

skill = TaskManagementSkill.from_default()
print(skill.instructions)
print(skill.metadata["triggers"])
