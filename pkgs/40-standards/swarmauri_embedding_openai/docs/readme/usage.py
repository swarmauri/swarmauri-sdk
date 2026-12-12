from inspect import signature

from swarmauri_embedding_openai import OpenAIEmbedding

print(signature(OpenAIEmbedding.infer_vector))
