import pytest
from swarmauri_intentresolver_llm import LLMIntentResolver


@pytest.mark.unit
@pytest.mark.parametrize(
    "raw",
    [
        '{"operation":"publish"}',
        '{"operation":"show","question":"yes?"}',
        "[]",
        "null",
        '{"operation":false}',
    ],
)
async def test_no_implicit_operation(raw):
    async def complete(prompt):
        return raw

    with pytest.raises((PermissionError, ValueError)):
        await LLMIntentResolver(
            operations=("show",), complete=complete
        ).resolve("show")
