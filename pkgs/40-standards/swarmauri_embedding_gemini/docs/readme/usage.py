from inspect import signature

from swarmauri_embedding_gemini import GeminiEmbedding

print(signature(GeminiEmbedding.infer_vector))
