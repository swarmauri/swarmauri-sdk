from swarmauri_skill_task_decomposition import TaskDecompositionSkill

skill = TaskDecompositionSkill.from_default()
print(skill.instructions)
print(skill.metadata["triggers"])
