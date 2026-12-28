from inspect import signature

from swarmauri_embedding_cohere import CohereEmbedding

print(signature(CohereEmbedding.infer_vector))
