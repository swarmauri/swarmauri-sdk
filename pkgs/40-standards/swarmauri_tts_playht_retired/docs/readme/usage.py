from importlib.metadata import distribution

from swarmauri_tts_playht_retired import PlayhtTTS

entries = distribution("swarmauri_tts_playht_retired").entry_points
entry = next(item for item in entries if item.name == "PlayhtTTS")
assert entry.load() is PlayhtTTS
