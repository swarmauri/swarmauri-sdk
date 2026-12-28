from swarmauri_livecapabilities_default import LiveCapabilities

item = LiveCapabilities(features={"tools"}, session_features={"interruption"})
assert item.supports("interruption") and item.supports("tools")
