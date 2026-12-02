from swarmauri_skill_image_signing import ImageSigningSkill


skill = ImageSigningSkill.from_default()
print(skill.allowed_tools)
print(skill.instructions)
