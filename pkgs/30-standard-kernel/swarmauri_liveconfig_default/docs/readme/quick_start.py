from swarmauri_liveconfig_default import LiveConfig

item = LiveConfig(requested_modalities=["audio"])
assert item.get_requested_modalities() == ["audio"]
