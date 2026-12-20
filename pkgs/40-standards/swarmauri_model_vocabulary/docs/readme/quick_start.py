from swarmauri_model_vocabulary import VocabularyModel
from swarmauri_core.models.IEmbeddingModel import EmbeddingRequest

model = VocabularyModel(vocabulary=("a", "b"))
print(model.embed(EmbeddingRequest(("a b b",))).vectors)
