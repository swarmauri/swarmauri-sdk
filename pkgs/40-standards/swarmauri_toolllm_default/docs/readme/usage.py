from importlib.metadata import distribution

from swarmauri_toolllm_default import ToolLLM

entries = distribution("swarmauri_toolllm_default").entry_points
entry = next(item for item in entries if item.name == "ToolLLM")
assert entry.load() is ToolLLM
