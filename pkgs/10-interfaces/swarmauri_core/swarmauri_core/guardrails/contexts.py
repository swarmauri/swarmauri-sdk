"""Typed operation data with metadata compatibility for existing policies."""

from dataclasses import dataclass

from .IGuardrail import GuardrailContext


@dataclass(frozen=True, kw_only=True)
class AgentGuardrailContext(GuardrailContext):
    agent_id: str | None = None
    run_id: str | None = None
    iteration: int | None = None
    elapsed_seconds: float | None = None

    def __post_init__(self):
        super().__post_init__()
        details = dict(self.metadata)
        if self.iteration is not None:
            details["iteration"] = self.iteration
        if self.elapsed_seconds is not None:
            details["elapsed_seconds"] = self.elapsed_seconds
        if self.run_id is not None:
            details["run_id"] = self.run_id
        object.__setattr__(self, "metadata", details)


@dataclass(frozen=True, kw_only=True)
class ToolGuardrailContext(GuardrailContext):
    tool_name: str
    call_id: str | None = None

    def __post_init__(self):
        super().__post_init__()
        object.__setattr__(
            self,
            "metadata",
            {
                **self.metadata,
                "tool_name": self.tool_name,
                "call_id": self.call_id,
            },
        )


@dataclass(frozen=True, kw_only=True)
class ModelGuardrailContext(GuardrailContext):
    model_name: str | None = None

    def __post_init__(self):
        super().__post_init__()
        object.__setattr__(
            self, "metadata", {**self.metadata, "model": self.model_name}
        )


@dataclass(frozen=True, kw_only=True)
class ModelProviderGuardrailContext(GuardrailContext):
    provider_name: str
    capability: str
    model_name: str | None = None


@dataclass(frozen=True, kw_only=True)
class PipelineGuardrailContext(GuardrailContext):
    """A pipeline dispatch with its configured execution mode."""

    pipeline_id: str
    task_count: int
    parallel: bool = False


@dataclass(frozen=True, kw_only=True)
class WorkflowGuardrailContext(GuardrailContext):
    """A driver step for a checkpointed execution."""

    execution_id: str
    driver: str
    revision: int
