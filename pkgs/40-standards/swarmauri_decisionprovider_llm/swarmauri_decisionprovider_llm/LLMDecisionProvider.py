"""Resolve structured task decisions from an asynchronous model completion."""

import json
from collections.abc import Awaitable, Callable
from dataclasses import asdict
from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.decisions import DecisionProviderBase
from swarmauri_core.decisions import Decision


@ComponentBase.register_type(DecisionProviderBase, "LLMDecisionProvider")
class LLMDecisionProvider(DecisionProviderBase):
    """Parse structured decisions from a model completion."""

    type: Literal["LLMDecisionProvider"] = "LLMDecisionProvider"
    complete: Callable[[str], Awaitable[str]] = Field(exclude=True, repr=False)

    async def decide(self, observation):
        prompt = json.dumps(
            {
                "instruction": (
                    "Choose one allowed decision as a JSON object "
                    "with action and optional target and driver. To "
                    "clarify or confirm, provide a nonempty "
                    "question. Return null to abstain."
                ),
                "observation": asdict(observation),
            }
        )
        data = json.loads(await self.complete(prompt))
        if data is None:
            return None
        if (
            not isinstance(data, dict)
            or set(data) - {"action", "target", "question", "driver"}
            or not all(isinstance(v, str) for v in data.values())
            or "action" not in data
        ):
            raise ValueError("Invalid decision response")
        choice = Decision(**data)
        if choice.action in ("clarify", "confirm"):
            if not choice.question.strip() or choice.target or choice.driver:
                raise ValueError("Expected a question")
            option = Decision(choice.action)
        else:
            option = choice
        if option not in observation.allowed:
            raise PermissionError("Decision outside offered actions")
        return choice
