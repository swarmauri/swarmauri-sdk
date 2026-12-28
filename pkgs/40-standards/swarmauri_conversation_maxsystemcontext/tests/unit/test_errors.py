from types import SimpleNamespace

import pytest
from swarmauri_base.conversations.IndexErrorWithContext import (
    IndexErrorWithContext,
)
from swarmauri_conversation_maxsystemcontext import (
    MaxSystemContextConversation,
)


@pytest.mark.unit
def test_trimming_error_preserves_cause_without_printing_source(capsys):
    history = SimpleNamespace(max_size=-1, _history=[object()])
    with pytest.raises(IndexErrorWithContext) as error:
        MaxSystemContextConversation._enforce_max_size_limit(history)
    assert isinstance(error.value.__cause__, IndexError)
    assert error.value.original_exception is error.value.__cause__
    assert not hasattr(error.value, "stack_info")
    assert capsys.readouterr() == ("", "")
