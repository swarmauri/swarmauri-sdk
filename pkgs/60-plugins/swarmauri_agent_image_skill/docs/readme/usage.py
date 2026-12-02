from pathlib import Path

from swarmauri_agent_image_skill import ImageSkillAgent


def export(model, toolkit, destination: Path):
    agent = ImageSkillAgent(llm=model, toolkit=toolkit)
    result = agent.exec(
        "Generate an image of a blue ceramic mug and sign it.",
        skill_names=["image-generation", "image-signing"],
    )
    if not result.signing_results:
        raise RuntimeError("No image signature was returned")
    signature = result.signing_results[0]
    artifact_id = signature["artifact_id"]
    destination.write_bytes(toolkit.read_image(artifact_id))
    destination.with_suffix(".jws.json").write_bytes(
        toolkit.read_signature(artifact_id, signature["signature_id"])
    )
    return result
