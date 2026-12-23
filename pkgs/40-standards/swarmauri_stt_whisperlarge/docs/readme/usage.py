from importlib.metadata import distribution

from swarmauri_stt_whisperlarge import WhisperLargeSTT

entries = distribution("swarmauri_stt_whisperlarge").entry_points
entry = next(item for item in entries if item.name == "WhisperLargeSTT")
assert entry.load() is WhisperLargeSTT
