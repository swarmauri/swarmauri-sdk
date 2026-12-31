from swarmauri_evaluator_instruction_adherence import (
    InstructionAdherenceEvaluator,
)

provider = InstructionAdherenceEvaluator()
print(provider.evaluate({"format": True, "no_echo": False}))
