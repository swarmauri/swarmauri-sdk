from swarmauri_model_vocabulary import VocabularyModel
from swarmauri_modelrecords_default import EmbeddingRequest

model = VocabularyModel(vocabulary=("a", "b"))
print(model.embed(EmbeddingRequest(("a b b",))).vectors)
