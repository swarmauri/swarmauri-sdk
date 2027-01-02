from swarmauri_optimizer_instruction import InstructionOptimizer

provider = InstructionOptimizer()
print(provider.evaluate({"a": (1, 2), "b": (2, 2)}, incumbent="a"))
