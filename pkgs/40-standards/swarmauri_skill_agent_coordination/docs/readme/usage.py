from swarmauri_skill_agent_coordination import AgentCoordinationSkill

skill = AgentCoordinationSkill.from_default()
print(skill.instructions)
print(skill.metadata["triggers"])
