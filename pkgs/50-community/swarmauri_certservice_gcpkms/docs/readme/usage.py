from swarmauri_certservice_gcpkms import GcpKmsCertService
from swarmauri_standard.records.crypto import CryptoKeyRef

service = GcpKmsCertService()
key = CryptoKeyRef(
    version=1,
    key_type="opaque",
    uses=("sign",),
    export_policy="none",
    kid="projects/my-project/locations/us-central1/keyRings/pki/cryptoKeys/root/cryptoKeyVersions/1",
)

print(service.supports()["features"])
