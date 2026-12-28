from swarmauri_base.live_models.LiveConfig import LiveConfig


class XAIRealtimeConfigMapper:
    def map(self, config: LiveConfig) -> dict:
        return {
            "type": "session.update",
            "session": {
                "modalities": config.requested_modalities,
                **config.provider_options.get("session", {}),
            },
        }
