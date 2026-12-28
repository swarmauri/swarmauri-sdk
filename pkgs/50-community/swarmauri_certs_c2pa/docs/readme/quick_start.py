from swarmauri_certs_c2pa import C2paCertService

service = C2paCertService(
    product="Example",
    organization="Example Org",
    country="US",
    record_id="c92fe8f7-f828-45f4-9420-f068c5186692",
    public_key_der=b"example",
)
print(service.supports())
