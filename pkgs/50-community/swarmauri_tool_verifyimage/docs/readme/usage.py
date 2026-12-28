from pathlib import Path
from sys import argv

from swarmauri_tool_verifyimage import VerifyImageTool

if __name__ == "__main__":
    image, sidecar, trusted_key = map(Path, argv[1:])
    tool = VerifyImageTool(
        image=image.read_bytes(),
        signature_file=sidecar.read_bytes(),
        public_key=trusted_key.read_bytes(),
    )
    result = tool()
    print(result)
    raise SystemExit(
        {"verified": 0, "invalid": 1, "verification_error": 2}[
            result["status"]
        ]
    )
