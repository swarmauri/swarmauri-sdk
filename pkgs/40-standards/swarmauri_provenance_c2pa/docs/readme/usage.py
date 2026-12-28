from swarmauri_provenance_c2pa import C2paProvenance

import asyncio
from base64 import b64decode
from swarmauri_standard.records.provenance import Artifact
from swarmauri_base.provenance.enums import Status

image = Artifact(
    b64decode(
        "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAA"
        "C0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII="
    ),
    "image/png",
    "pixel.png",
)
provider = C2paProvenance()
result = asyncio.run(provider.verify(image))
assert result.status == Status.ABSENT
print(result.status.value)
