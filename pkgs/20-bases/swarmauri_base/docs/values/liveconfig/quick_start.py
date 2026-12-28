from swarmauri_base.live_models import LiveConfig

item = LiveConfig(requested_modalities=["audio"])
assert item.get_requested_modalities() == ["audio"]
