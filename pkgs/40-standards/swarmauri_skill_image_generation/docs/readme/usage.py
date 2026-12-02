from swarmauri_skill_image_generation import ImageGenerationSkill


skill = ImageGenerationSkill.from_default()
print(skill.allowed_tools)
print(skill.instructions)
