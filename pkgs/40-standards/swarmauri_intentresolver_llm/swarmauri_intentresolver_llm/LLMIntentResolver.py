"""Interpret user prompts as allowed operations or clarification questions."""

import json
from collections.abc import Awaitable, Callable
from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.intents import IntentResolverBase
from swarmauri_intent_default import Intent


@ComponentBase.register_type(IntentResolverBase, "LLMIntentResolver")
class LLMIntentResolver(IntentResolverBase):
    """Map user prompts to operations or questions."""

    type: Literal["LLMIntentResolver"] = "LLMIntentResolver"
    operations: tuple[str, ...] = Field(min_length=1)
    complete: Callable[[str], Awaitable[str]] = Field(exclude=True, repr=False)

    async def resolve(self, prompt):
        raw = await self.complete(
            json.dumps(
                {
                    "instruction": (
                        "Return a JSON object with exactly one key, "
                        "operation from the offered list or question "
                        "for clarification."
                    ),
                    "operations": self.operations,
                    "prompt": prompt,
                }
            )
        )
        data = json.loads(raw)
        if (
            not isinstance(data, dict)
            or len(data) != 1
            or not all(isinstance(v, str) and v.strip() for v in data.values())
        ):
            raise ValueError("Invalid intent")
        if "question" in data:
            return Intent(None, data["question"])
        if data.get("operation") not in self.operations:
            raise PermissionError("Unknown intent operation")
        return Intent(data["operation"])
