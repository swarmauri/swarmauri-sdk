from swarmauri_tool_verifyimage import VerifyImageTool

tool = VerifyImageTool(
    image=b"sample", signature_file=b"{}", public_key=bytes(32)
)
print(tool()["status"])
