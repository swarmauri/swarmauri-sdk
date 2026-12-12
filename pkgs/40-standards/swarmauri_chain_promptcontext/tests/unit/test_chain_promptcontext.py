import pytest
from swarmauri_base.prompts.PromptMatrixBase import PromptMatrixBase

from swarmauri_chain_promptcontext import PromptContextChain


@pytest.mark.unit
def test_empty_prompt_matrix_initializes_empty_responses():
    chain = PromptContextChain(prompt_matrix=PromptMatrixBase(matrix=[]))
    assert chain.response_matrix.shape == (0, 0)
    assert chain.type == "PromptContextChain"
