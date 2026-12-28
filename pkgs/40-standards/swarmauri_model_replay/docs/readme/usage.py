from swarmauri_model_replay import ReplayModel
from swarmauri_core.models.ITextGenerationModel import GenerationRequest

model = ReplayModel(records={"abc": "ok"})
print(model.generate(GenerationRequest("abc")).input_tokens)
