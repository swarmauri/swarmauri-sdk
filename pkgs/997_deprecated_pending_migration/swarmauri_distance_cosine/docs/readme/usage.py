from swarmauri_base.vector_stores import VectorStoreRetrieveMixin
from swarmauri_similarity_cosine import CosineSimilarity

query = [1.0, 0.0]
candidates = [[0.0, 1.0], [2.0, 0.0], [-1.0, 0.0]]
scores = CosineSimilarity().similarities(query, candidates)
indices = VectorStoreRetrieveMixin.top_k_indices(scores, 2, descending=True)
assert indices == [1, 0]
