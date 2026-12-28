"""Configure live sessions, requested modalities and tools."""

from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.live_models.LiveConfigBase import LiveConfigBase


@ComponentBase.register_type(LiveConfigBase, "LiveConfig")
class LiveConfig(LiveConfigBase):
    """Configure live sessions, requested modalities and tools."""

    type: Literal["LiveConfig"] = "LiveConfig"
