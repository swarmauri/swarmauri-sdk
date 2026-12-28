from swarmauri_base.live_models import LiveCapabilities

item = LiveCapabilities(features={"tools"}, session_features={"interruption"})
assert item.supports("interruption") and item.supports("tools")
