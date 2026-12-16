from swarmauri_skill_delegation import DelegationSkill

skill = DelegationSkill.from_default()
print(skill.instructions)
print(skill.metadata["triggers"])
