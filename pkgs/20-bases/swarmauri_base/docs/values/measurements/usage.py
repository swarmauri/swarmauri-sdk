from swarmauri_base.measurements import ConfusionMatrix

item = ConfusionMatrix(4, 1, 2)
assert item.true_positive == 4
restored = ConfusionMatrix(**item.to_payload())
assert restored == item
