from swarmauri_base.vector_stores import SimilarityVectorStoreComparator
from swarmauri_similarity_cosine import CosineSimilarity

comparator = SimilarityVectorStoreComparator(CosineSimilarity())
query = [1.0, 0.0]
candidates = [[0.0, 1.0], [2.0, 0.0], [-1.0, 0.0]]
assert comparator.top_k_indices(query, candidates, top_k=2) == [1, 0]
