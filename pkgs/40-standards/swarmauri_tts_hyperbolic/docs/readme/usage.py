from importlib.metadata import distribution

from swarmauri_tts_hyperbolic import HyperbolicTTS

entries = distribution("swarmauri_tts_hyperbolic").entry_points
entry = next(item for item in entries if item.name == "HyperbolicTTS")
assert entry.load() is HyperbolicTTS
