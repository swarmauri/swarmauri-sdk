from swarmauri_base.vector_stores import SimilarityVectorStoreComparator
from swarmauri_similarity_cosine import CosineSimilarity

comparator = SimilarityVectorStoreComparator(CosineSimilarity())
assert comparator.top_k_indices([1, 0], [[0, 1], [2, 0]], 1) == [1]
