"""Function-scoped fixtures for workflow and invocation tests."""

import pytest
import pytest_asyncio


@pytest_asyncio.fixture
async def workflow_tokens():
    """Issue independent local signing credentials for one test."""
    from .local import ephemeral_tokens

    return await ephemeral_tokens()


@pytest.fixture
def document_model_factory():
    """Supply a model constructor without contacting an inference provider."""
    from .local import ScriptedDocumentModel

    return ScriptedDocumentModel
