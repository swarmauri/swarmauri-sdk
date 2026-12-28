from swarmauri_similarity_cosine import CosineSimilarity

similarity = CosineSimilarity()
assert similarity.similarity([1, 0], [0, 1]) == 0
