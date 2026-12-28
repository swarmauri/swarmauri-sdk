from typing import Literal

from pydantic import ConfigDict, Field
from swarmauri_core.pipelines.IPipeline import IPipeline

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.guardrails import GuardrailMixin


@ComponentBase.register_model()
class PipelineBase(GuardrailMixin, IPipeline, ComponentBase):
    """Shared component identity and execution guard boundary."""

    _guard_operations = {"execute": "pipeline.execute"}
    resource: str | None = Field(
        default=ResourceTypes.PIPELINE.value, frozen=True
    )
    model_config = ConfigDict(extra="forbid", arbitrary_types_allowed=True)
    type: Literal["PipelineBase"] = "PipelineBase"
