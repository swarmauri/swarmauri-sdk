from inspect import signature

from swarmauri_embedding_local_tfidf import TfidfEmbedding

print(signature(TfidfEmbedding.extract_features))
