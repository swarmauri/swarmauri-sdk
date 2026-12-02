from swarmauri_agent_image_skill import ImageSkillAgent


def run(model, toolkit):
    agent = ImageSkillAgent(llm=model, toolkit=toolkit)
    return agent.exec(
        "Generate an image of a blue ceramic mug and sign it.",
        skill_names=["image-generation", "image-signing"],
    )
