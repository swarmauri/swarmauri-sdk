from swarmauri_similarity_cosine import CosineSimilarity

similarity = CosineSimilarity().similarity([1.0, 0.0], [2.0, 0.0])
distance = 1.0 - similarity
assert similarity == 1.0
assert distance == 0.0
