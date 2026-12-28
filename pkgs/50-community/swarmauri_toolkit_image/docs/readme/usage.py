from pathlib import Path


def save_first_signed_image(toolkit, result, output: Path):
    if result["status"] != "signed":
        raise RuntimeError(result["status"])
    signature = result["signatures"][0]
    artifact_id = signature["artifact_id"]
    output.write_bytes(toolkit.read_image(artifact_id))
    output.with_suffix(".jws.json").write_bytes(
        toolkit.read_signature(artifact_id, signature["signature_id"])
    )
