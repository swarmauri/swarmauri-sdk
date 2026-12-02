from pathlib import Path

from quick_start import run


def export(model, toolkit, destination: Path):
    result = run(model, toolkit)
    if not result.signing_results:
        raise RuntimeError("No image signature was returned")
    signature = result.signing_results[0]
    artifact_id = signature["artifact_id"]
    destination.write_bytes(toolkit.read_image(artifact_id))
    destination.with_suffix(".jws.json").write_bytes(
        toolkit.read_signature(artifact_id, signature["signature_id"])
    )
    return result
