from swarmauri_pseudometric_wasserstein import WassersteinPseudometric

distance = WassersteinPseudometric().distance([1, 2], [2, 1, 2, 1])
assert distance == 0.0
print(distance)
