"""Exercise late registration in an isolated interpreter."""

import subprocess
import sys
from pathlib import Path

import pytest


@pytest.mark.unit
def test_nested_registered_variants():
    subprocess.run(
        [sys.executable, "-I", str(Path(__file__))],
        check=True,
        timeout=90,
    )


if __name__ == "__main__":
    from typing import Literal

    from swarmauri_base.ComponentBase import ComponentBase
    from swarmauri_base.agents.RealtimeAgentBase import RealtimeAgentBase
    from swarmauri_base.chains.ChainBase import ChainBase
    from swarmauri_base.chains.ChainContextBase import ChainContextBase
    from swarmauri_base.chains.ChainStepBase import ChainStepBase
    from swarmauri_base.chains.PromptContextChainBase import (
        PromptContextChainBase,
    )
    from swarmauri_base.conversations.ConversationBase import ConversationBase
    from swarmauri_base.ensembles.EnsembleBase import EnsembleBase
    from swarmauri_base.live_models.LiveModelBase import LiveModelBase
    from swarmauri_base.live_models.LiveConfig import LiveConfig
    from swarmauri_base.llms.LLMBase import LLMBase
    from swarmauri_base.prompts.PromptMatrixBase import PromptMatrixBase
    from swarmauri_base.toolkits.ToolkitBase import ToolkitBase
    from swarmauri_base.tools.ParameterBase import ParameterBase
    from swarmauri_base.tools.ToolBase import ToolBase
    from swarmauri_base.tools.ToolExecutorBase import ToolExecutorBase

    def unused(*args, **kw):
        raise AssertionError("Deserializing must not run a provider")

    def variant(base):
        name = "Local" + base.__name__
        cls = type(
            name,
            (base,),
            {
                "__annotations__": {"type": Literal[name], "marker": str},
                "type": name,
                "marker": "default",
                **{k: unused for k in base.__abstractmethods__},
            },
        )
        return ComponentBase.register_type(base, name)(cls)

    def reload(obj):
        return type(obj).model_validate_json(obj.model_dump_json())

    def check(child):
        assert child.marker == "edited"
        assert type(child).__name__ == child.type

    with pytest.raises(ValueError):
        EnsembleBase(llms={"bad": {"type": "Unknown"}})
    Chain = variant(ChainBase)
    Tool = variant(ToolBase)
    Parameter = variant(ParameterBase)
    Step = variant(ChainStepBase)
    Matrix = variant(PromptMatrixBase)
    Model = variant(LLMBase)
    Realtime = variant(RealtimeAgentBase)
    Live = variant(LiveModelBase)
    Conversation = variant(ConversationBase)
    Toolkit = variant(ToolkitBase)
    Executor = variant(ToolExecutorBase)

    tool = Tool(
        name="local",
        parameters=[
            Parameter(
                name="p", description="p", input_type="string", marker="edited"
            )
        ],
        marker="edited",
    )
    check(reload(tool).parameters[0])
    raw = {
        "name": "p",
        "description": "p",
        "input_type": "string",
        "required": True,
    }
    legacy = Tool(name="old", parameters=[raw], marker="edited")
    assert type(reload(legacy).parameters[0]) is ParameterBase
    assert "type" not in raw
    import pytest

    with pytest.raises(ValueError, match="union_tag_invalid"):
        Tool(
            name="bad",
            parameters=[dict(raw, type="MissingParameter")],
            marker="edited",
        )
    step = Step(key="step", method=tool, marker="edited")
    for host in (Chain, ChainContextBase):
        restored = reload(host(steps=[step]))
        check(restored.steps[0])
        check(restored.steps[0].method)
    matrix = Matrix(matrix=[["sentinel"]], marker="edited")
    restored = reload(
        PromptContextChainBase(prompt_matrix=matrix, response_matrix=matrix)
    )
    check(restored.prompt_matrix)
    check(restored.response_matrix)
    assert restored.response_matrix.matrix == [["sentinel"]]
    check(
        reload(EnsembleBase(llms={"test": Model(marker="edited")})).llms[
            "test"
        ]
    )
    restored = reload(
        Realtime(
            live_model=Live(capabilities={}, marker="edited"),
            config=LiveConfig(),
            toolkit=Toolkit(marker="edited"),
            conversation=Conversation(marker="edited"),
            tool_executor=Executor(marker="edited"),
        )
    )
    for field in ("conversation", "toolkit", "tool_executor", "live_model"):
        check(getattr(restored, field))
