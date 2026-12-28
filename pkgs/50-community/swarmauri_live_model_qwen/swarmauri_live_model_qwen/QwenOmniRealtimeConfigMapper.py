from swarmauri_base.live_models.LiveConfig import LiveConfig


class QwenOmniRealtimeConfigMapper:
    def map(self, config: LiveConfig) -> dict:
        return {
            "event_id": "swarmauri-setup",
            "type": "session.update",
            "session": {
                "modalities": config.requested_modalities,
                **config.provider_options.get("session", {}),
            },
        }
