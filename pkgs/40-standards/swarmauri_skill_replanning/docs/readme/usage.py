from swarmauri_skill_replanning import ReplanningSkill

skill = ReplanningSkill.from_default()
print(skill.instructions)
print(skill.metadata["triggers"])
