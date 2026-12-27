from importlib.metadata import distribution

from swarmauri_stt_openai import OpenaiSTT

entries = distribution("swarmauri_stt_openai").entry_points
entry = next(item for item in entries if item.name == "OpenaiSTT")
assert entry.load() is OpenaiSTT
