from importlib.metadata import distribution

from swarmauri_stt_groq import GroqSTT

entries = distribution("swarmauri_stt_groq").entry_points
entry = next(item for item in entries if item.name == "GroqSTT")
assert entry.load() is GroqSTT
