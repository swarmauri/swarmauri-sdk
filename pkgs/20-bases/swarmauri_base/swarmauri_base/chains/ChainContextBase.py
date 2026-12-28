from swarmauri_base.DynamicBase import FullUnion
import re
from typing import Any, Literal

from pydantic import ConfigDict, Field
from swarmauri_core.chains.IChainContext import IChainContext

from swarmauri_base.chains.ChainStepBase import ChainStepBase
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class ChainContextBase(IChainContext, ComponentBase):
    steps: list[FullUnion[ChainStepBase]] = []
    context: dict = {}
    resource: str | None = Field(default=ResourceTypes.CHAIN.value)
    model_config = ConfigDict(extra="forbid", arbitrary_types_allowed=True)
    type: Literal["ChainContextBase"] = "ChainContextBase"

    def update(self, **kwargs):
        self.context.update(kwargs)

    def get_value(self, key: str) -> Any:
        return self.context.get(key)

    def _resolve_fstring(self, template: str) -> str:
        pattern = re.compile(r"\{([^}]+)\}")

        def replacer(match):
            expression = match.group(1).strip()
            try:
                return str(self.context[expression])
            except KeyError:
                return f"{{{expression}}}"

        return pattern.sub(replacer, template)

    def _resolve_placeholders(self, value: Any) -> Any:
        if isinstance(value, str):
            return self._resolve_fstring(value)
        elif isinstance(value, dict):
            return {k: self._resolve_placeholders(v) for k, v in value.items()}
        elif isinstance(value, list):
            return [self._resolve_placeholders(v) for v in value]
        else:
            return value

    def _resolve_ref(self, value: Any) -> Any:
        if isinstance(value, str) and value.startswith("$"):
            placeholder = value[1:]
            return placeholder
        return value
