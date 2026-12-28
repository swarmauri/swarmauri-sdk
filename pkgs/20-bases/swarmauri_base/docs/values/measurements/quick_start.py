from swarmauri_base.measurements import ConfusionMatrix

item = ConfusionMatrix(4, 1, 2)
assert item.true_positive == 4
