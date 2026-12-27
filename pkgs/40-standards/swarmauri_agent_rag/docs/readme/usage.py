from importlib.metadata import distribution

from swarmauri_agent_rag import RagAgent

entries = distribution("swarmauri_agent_rag").entry_points
entry = next(item for item in entries if item.name == "RagAgent")
assert entry.load() is RagAgent
