from swarmauri_liveconfig_default import LiveConfig

item = LiveConfig(requested_modalities=["audio"])
assert item.get_requested_modalities() == ["audio"]
encoded = item.model_dump_json()
restored = LiveConfig.model_validate_json(encoded)
assert restored == item
