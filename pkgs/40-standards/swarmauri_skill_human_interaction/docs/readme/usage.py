from swarmauri_skill_human_interaction import HumanInteractionSkill

skill = HumanInteractionSkill.from_default()
print(skill.instructions)
print(skill.metadata["triggers"])
