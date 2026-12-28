from typing import ClassVar, Literal
from swarmauri_crypto_openssl import OpenSslCrypto
from swarmauri_base.crypto.errors import UnsupportedAlgorithm
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.crypto.CryptoBase import CryptoBase


@ComponentBase.register_type(CryptoBase, "AesCrypto")
class AesCrypto(OpenSslCrypto):
    type: Literal["AesCrypto"] = "AesCrypto"
    algorithms: ClassVar[tuple[str, ...]] = ("AES-256-GCM",)

    def _kem_alg(self, key, use, alg):
        raise UnsupportedAlgorithm("Symmetric provider does not support KEM")

    def supports(self):
        algorithms = self.algorithms
        return {
            op: algorithms for op in ("encrypt", "decrypt", "wrap", "unwrap")
        }
