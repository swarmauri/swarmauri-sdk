from swarmauri_model_simulated import SimulatedModel
from swarmauri_base.models import GenerationRequest

model = SimulatedModel()
print(model.generate(GenerationRequest("abc")).input_tokens)
