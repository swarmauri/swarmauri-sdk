from swarmauri_agent_image_tool import ImageToolAgent


def run(model, toolkit):
    agent = ImageToolAgent(llm=model, toolkit=toolkit)
    return agent.exec("Generate an image of a blue ceramic mug and sign it.")
