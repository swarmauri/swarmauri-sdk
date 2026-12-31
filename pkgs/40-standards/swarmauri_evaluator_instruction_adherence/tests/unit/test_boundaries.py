import pytest
from swarmauri_evaluator_instruction_adherence import (
    InstructionAdherenceEvaluator,
)


@pytest.mark.unit
def test_boundaries():
    ev = InstructionAdherenceEvaluator()
    assert ev.evaluate({"all": True})
    for x in [{}, {"x": 1}]:
        with pytest.raises(ValueError):
            ev.evaluate(x)
