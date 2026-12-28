"""Describe realtime model modalities and session features."""

from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.live_models.LiveCapabilitiesBase import (
    LiveCapabilitiesBase,
)


@ComponentBase.register_type(LiveCapabilitiesBase, "LiveCapabilities")
class LiveCapabilities(LiveCapabilitiesBase):
    """Describe realtime model modalities and session features."""

    type: Literal["LiveCapabilities"] = "LiveCapabilities"
