from swarmauri_evaluator_modality import ModalityEvaluator

provider = ModalityEvaluator()
print(provider.evaluate("Lee must return it.", expected="must"))
