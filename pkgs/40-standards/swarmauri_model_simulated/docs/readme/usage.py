from swarmauri_model_simulated import SimulatedModel
from swarmauri_modelrecords_default import GenerationRequest

model = SimulatedModel()
print(model.generate(GenerationRequest("abc")).input_tokens)
