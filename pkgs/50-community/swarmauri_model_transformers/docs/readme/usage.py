from swarmauri_model_transformers import TransformersModel
from swarmauri_core.models.ITextGenerationModel import GenerationRequest


# A lightweight test double avoids model downloads.
class ExampleEngine:
    def encode(self, packet):
        return tuple(packet)

    def complete(self, ids, *, max_tokens):
        return ("offline", len(ids), 1)


model = TransformersModel(engine=ExampleEngine())
print(model.generate(GenerationRequest("abc")).input_tokens)
