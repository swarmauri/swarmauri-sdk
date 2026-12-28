from swarmauri_model_vocabulary import VocabularyModel
from swarmauri_base.models import EmbeddingRequest

model = VocabularyModel(vocabulary=("a", "b"))
print(model.embed(EmbeddingRequest(("a b b",))).vectors)
