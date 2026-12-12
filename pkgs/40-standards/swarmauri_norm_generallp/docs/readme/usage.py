from swarmauri_norm_generallp import GeneralLpNorm

norm = GeneralLpNorm(p=2)
assert norm.compute([3, 4]) == 5
