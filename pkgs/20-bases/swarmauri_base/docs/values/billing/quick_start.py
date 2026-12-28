from swarmauri_base.billing import ProductSpec

product = ProductSpec(payload={"name": "Starter"})
assert product.resolve("name") == "Starter"
print(product.to_payload()["name"])
