from swarmauri_prompt_promptmatrix import PromptMatrix
from swarmauri_chain_chainstep import ChainStep
from typing import Literal

from swarmauri_base.chains.PromptContextChainBase import PromptContextChainBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(PromptContextChainBase, "PromptContextChain")
class PromptContextChain(PromptContextChainBase):
    matrix_factory = PromptMatrix
    step_factory = ChainStep
    type: Literal["PromptContextChain"] = "PromptContextChain"
