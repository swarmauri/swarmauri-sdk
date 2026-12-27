from swarmauri_skill_image_verification import ImageVerificationSkill


skill = ImageVerificationSkill.from_default()
print(skill.allowed_tools)
print(skill.instructions)
