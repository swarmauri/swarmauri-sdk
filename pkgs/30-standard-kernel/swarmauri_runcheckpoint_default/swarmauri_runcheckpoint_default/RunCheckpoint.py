"""An opaque serialized run and its optimistic concurrency revision."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.run_stores import RunCheckpointBase


@ComponentBase.register_type(RunCheckpointBase, "RunCheckpoint")
class RunCheckpoint(RunCheckpointBase):
    """An opaque serialized run and its optimistic concurrency revision."""

    type: Literal["RunCheckpoint"] = "RunCheckpoint"
