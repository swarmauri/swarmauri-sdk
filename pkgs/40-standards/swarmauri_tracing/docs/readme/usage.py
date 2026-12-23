from importlib.metadata import distribution

from swarmauri_tracing import CallableTracer

entries = distribution("swarmauri_tracing").entry_points
entry = next(item for item in entries if item.name == "CallableTracer")
assert entry.load() is CallableTracer
