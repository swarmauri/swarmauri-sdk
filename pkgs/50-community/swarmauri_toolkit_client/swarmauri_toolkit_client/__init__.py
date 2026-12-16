from importlib.metadata import version
from .ClientToolkit import ClientToolkit as ClientToolkit

__version__ = version("swarmauri_toolkit_client")
from .ClientToolkit import ClientTool as ClientTool
