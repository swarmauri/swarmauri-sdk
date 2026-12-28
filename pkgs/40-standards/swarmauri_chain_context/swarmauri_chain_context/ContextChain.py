from typing import Any, Dict, Literal, Optional, Tuple

from swarmauri_base.chains.ChainContextBase import ChainContextBase
from swarmauri_base.ComponentBase import ComponentBase, SubclassUnion
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_core.chains.IChain import IChain
from swarmauri_core.chains.IChainStep import IChainStep

from swarmauri_chain_chainstep import ChainStep


@ComponentBase.register_type(ChainContextBase, "ContextChain")
class ContextChain(IChain, ChainContextBase):
    """
    Enhanced to support ChainSteps with return parameters, storing return
    values as instance state variables.
    Implements the IChain interface including get_schema_info and remove_step
    methods.
    """

    type: Literal["ContextChain"] = "ContextChain"

    def add_step(
        self,
        key: str | IChainStep | None = None,
        method: SubclassUnion[ToolBase] | None = None,
        args: Tuple = (),
        kwargs: Dict[str, Any] | None = None,
        ref: Optional[str] = None,
        *,
        step: IChainStep | None = None,
        **options: Any,
    ):
        if isinstance(key, IChainStep):
            if step is not None:
                raise TypeError("Supply only one step")
            step, key = key, None
        if step is not None:
            if (
                key is not None
                or method is not None
                or args
                or ref is not None
            ):
                raise TypeError("Cannot mix step with construction arguments")
            merged = {**step.kwargs, **(kwargs or {}), **options}
            self.steps.append(
                ChainStep(
                    key=step.get_key(),
                    method=step.method,
                    args=step.args,
                    kwargs=merged,
                    ref=getattr(step, "ref", None),
                )
            )
            return
        kwargs = {**(kwargs or {}), **options}
        # Directly store args, kwargs, and optionally a return_key without
        # resolving them
        step = ChainStep(
            key=key, method=method, args=args, kwargs=kwargs, ref=ref
        )
        self.steps.append(step)

    def remove_step(self, step: ChainStep) -> None:
        self.steps = [s for s in self.steps if s.key != step.key]

    def execute(self, *args, **kwargs) -> Dict[str, Any]:
        # Execute the chain and manage result storage based on return_key
        for step in self.steps:
            resolved_args = [
                self._resolve_placeholders(arg) for arg in step.args
            ]
            resolved_kwargs = {
                k: self._resolve_placeholders(v)
                for k, v in step.kwargs.items()
                if k != "ref"
            }
            result = step.method(*resolved_args, **resolved_kwargs)
            if step.ref:  # step.ref is used here as the return_key analogy
                resolved_ref = self._resolve_ref(step.ref)
                self.context[resolved_ref] = result
                self.update(
                    **{resolved_ref: result}
                )  # Update context with new state value
        return self.context  # or any specific result you intend to return
