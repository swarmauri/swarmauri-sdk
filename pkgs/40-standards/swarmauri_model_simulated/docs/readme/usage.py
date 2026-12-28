from swarmauri_model_simulated import SimulatedModel
from swarmauri_core.models.ITextGenerationModel import GenerationRequest

model = SimulatedModel()
print(model.generate(GenerationRequest("abc")).input_tokens)
