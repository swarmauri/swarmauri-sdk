from swarmauri_measurement_freshness import FreshnessMeasurement

provider = FreshnessMeasurement()
print(provider(data=[(60, 60)]))
