from swarmauri_measurement_block_bootstrap import BlockBootstrapMeasurement

provider = BlockBootstrapMeasurement()
print(provider.evaluate([2, 2, 2, 2], block=2, resamples=20).low)
