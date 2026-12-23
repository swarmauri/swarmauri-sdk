from importlib.metadata import distribution

from swarmauri_llm_default import LLM

entries = distribution("swarmauri_llm_default").entry_points
entry = next(item for item in entries if item.name == "LLM")
assert entry.load() is LLM
