from inspect import signature

from swarmauri_embedding_mistral import MistralEmbedding

print(signature(MistralEmbedding.infer_vector))
