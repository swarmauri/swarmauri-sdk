from swarmauri_billingrecords_default import ProductSpec

product = ProductSpec(payload={"name": "Starter"})
assert product.resolve("name") == "Starter"
print(product.to_payload()["name"])
