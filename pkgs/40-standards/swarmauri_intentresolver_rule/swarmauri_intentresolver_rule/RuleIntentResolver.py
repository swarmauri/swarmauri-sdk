"""Resolve exact user phrases to configured operations."""

from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.intents import IntentResolverBase
from swarmauri_intent_default import Intent


@ComponentBase.register_type(IntentResolverBase, "RuleIntentResolver")
class RuleIntentResolver(IntentResolverBase):
    """Resolve exact user phrases to configured operations."""

    type: Literal["RuleIntentResolver"] = "RuleIntentResolver"
    routes: dict[str, str] = Field(min_length=1)

    async def resolve(self, prompt):
        matches = {
            operation
            for phrase, operation in self.routes.items()
            if phrase.strip()
            and phrase.strip().casefold() == prompt.strip().casefold()
        }
        if len(matches) == 1:
            return Intent(matches.pop())
        return Intent(None, "Which operation did you mean?")
