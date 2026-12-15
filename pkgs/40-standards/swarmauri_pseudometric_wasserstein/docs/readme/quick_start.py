from swarmauri_pseudometric_wasserstein import WassersteinPseudometric

distance = WassersteinPseudometric().distance([0, 2], [1, 3])
assert distance == 1.0
print(distance)
