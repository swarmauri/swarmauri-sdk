from typing import ClassVar, Literal
from swarmauri_mre_crypto_mlkem import MlKemMreCrypto
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.mre_crypto.MreCryptoBase import MreCryptoBase


@ComponentBase.register_type(MreCryptoBase, "HybridMreCrypto")
class HybridMreCrypto(MlKemMreCrypto):
    type: Literal["HybridMreCrypto"] = "HybridMreCrypto"
    hybrid: ClassVar[bool] = True
    parameter_set: Literal["ML-KEM-768"] = "ML-KEM-768"
