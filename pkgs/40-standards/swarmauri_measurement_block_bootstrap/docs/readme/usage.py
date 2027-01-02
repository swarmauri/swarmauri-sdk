from swarmauri_measurement_block_bootstrap import BlockBootstrapMeasurement

provider = BlockBootstrapMeasurement()
print(
    provider.evaluate([4, 3, 2, 1], block=2, residual_slope=True, resamples=50)
)
