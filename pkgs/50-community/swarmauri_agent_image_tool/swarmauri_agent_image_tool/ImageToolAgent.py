"""Run the image toolkit with an SDK tool-step model and executor."""

from swarmauri_standard.tools.ToolExecutor import ToolExecutor
import asyncio
import json
from collections.abc import Iterable, Mapping
from typing import Any, Literal
from uuid import uuid4

from pydantic import BaseModel, Field
from swarmauri_base.agents.AgentBase import AgentBase
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_base.tools.ToolExecutorBase import ToolExecutorBase
from swarmauri_core.messages.IMessage import IMessage
from swarmauri_core.tool_llms import IToolStepModel
from swarmauri_core.tool_llms import IProposedToolCall
from swarmauri_toolstep_default import ToolStepResult
from swarmauri_toolkit_image import ImageToolkit


class ImageAgentResult(BaseModel):
    """Report the final message and image operations actually executed."""

    run_id: str
    status: Literal["completed", "step_limit"]
    message: str | None
    images: list[dict[str, Any]] = Field(default_factory=list)
    signing_results: list[dict[str, Any]] = Field(default_factory=list)
    errors: list[dict[str, Any]] = Field(default_factory=list)
    retry_batch_ids: list[str] = Field(default_factory=list)

    def record(self, outcome: dict[str, Any]) -> None:
        """Collect image and signature results from an executed tool."""
        for artifact in outcome.get("artifacts", []):
            self.images.append({**artifact, "signing_status": "unsigned"})
        if "retry_batch_id" in outcome:
            self.retry_batch_ids.append(outcome["retry_batch_id"])
        if outcome["status"] not in {"signed", "generated"}:
            self.errors.append(outcome)
            return

        signatures = outcome.get("signatures", [])
        if outcome["status"] == "signed" and "artifact_id" in outcome:
            signatures = [outcome]
        for signature in signatures:
            self.signing_results.append(signature)
            for image in self.images:
                if image["artifact_id"] == signature["artifact_id"]:
                    image["signing_status"] = "signed"


@ComponentBase.register_type(AgentBase, "ImageToolAgent")
class ImageToolAgent(AgentBase):
    """Generate and sign scoped images with a tool-step model."""

    type: Literal["ImageToolAgent"] = "ImageToolAgent"
    llm: IToolStepModel = Field(exclude=True)
    toolkit: ImageToolkit = Field(exclude=True)
    max_steps: int = Field(default=16, gt=0)

    @staticmethod
    def _prompt(input_str: str | IMessage | None) -> str:
        if isinstance(input_str, IMessage):
            input_str = input_str.content
        if not isinstance(input_str, str) or not input_str.strip():
            raise ValueError("A text prompt is required")
        return input_str

    def exec(
        self,
        input_str: str | IMessage | None = "",
        llm_kwargs: dict | None = None,
    ) -> ImageAgentResult:
        """Run an image request and report the actual tool outcomes."""
        if llm_kwargs:
            raise ValueError(
                "Configure tool-step model options on the model instance"
            )
        return self._run(
            self._prompt(input_str), tool_names=self.toolkit.tools
        )

    async def aexec(
        self,
        input_str: str | IMessage | None = "",
        llm_kwargs: dict | None = None,
    ) -> ImageAgentResult:
        """Run the synchronous model and tools off the event loop."""
        return await asyncio.to_thread(self.exec, input_str, llm_kwargs)

    def _run(
        self, prompt: str, *, tool_names: Iterable[str]
    ) -> ImageAgentResult:
        tools = {
            name: self.toolkit.get_tool_by_name(name) for name in tool_names
        }
        executor = ToolExecutor()
        result = ImageAgentResult(
            run_id=uuid4().hex, status="step_limit", message=None
        )
        history = self.llm.initial_tool_history(prompt)
        seen_calls: set[str] = set()
        for _ in range(self.max_steps):
            step = self.llm.propose_step(list(history), tools)
            history.extend(step.items)
            if not step.calls:
                result.status = "completed"
                result.message = step.content
                break
            settled = []
            for call in step.calls:
                if call.call_id in seen_calls:
                    outcome = {"status": "duplicate_tool_call"}
                else:
                    seen_calls.add(call.call_id)
                    outcome = self._dispatch(
                        executor, tools, call, result.run_id
                    )
                result.record(outcome)
                settled.append(ToolStepResult(call=call, value=outcome))
            history.extend(self.llm.format_tool_results(settled))
        return result

    @staticmethod
    def _dispatch(
        executor: ToolExecutorBase,
        tools: Mapping[str, ToolBase],
        call: IProposedToolCall,
        run_id: str,
    ) -> dict[str, Any]:
        if call.name not in tools:
            return {"status": "tool_unavailable"}
        try:
            arguments = (
                json.loads(call.arguments)
                if isinstance(call.arguments, str)
                else call.arguments
            )
        except ValueError:
            return {"status": "invalid_tool_arguments"}
        if not isinstance(arguments, dict):
            return {"status": "invalid_tool_arguments"}

        execution = executor.execute(
            tools[call.name],
            arguments,
            call_id=call.call_id,
            context={"session_id": run_id},
        )
        if execution.status == "completed" and isinstance(
            execution.value, dict
        ):
            return execution.value
        # Provider exceptions may include signed URLs or other request details.
        operation = (
            "generation" if call.name == "GenerateImageTool" else "signing"
        )
        return {"status": f"{operation}_failed"}
