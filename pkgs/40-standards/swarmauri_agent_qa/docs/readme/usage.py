from importlib.metadata import distribution

from swarmauri_agent_qa import QAAgent

entries = distribution("swarmauri_agent_qa").entry_points
entry = next(item for item in entries if item.name == "QAAgent")
assert entry.load() is QAAgent
