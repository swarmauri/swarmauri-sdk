from swarmauri_tool_jupyterstartkernel import JupyterStartKernelTool

tool = JupyterStartKernelTool()
result = tool(kernel_name="python3")

try:
    print(result)
finally:
    manager = tool.get_kernel_manager()
    if manager is not None:
        manager.shutdown_kernel(now=True)
