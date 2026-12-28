from importlib.metadata import version

from .C2paProvenance import C2paProvenance
from .trust import C2paTrustPins, C2paTrustStore, C2paVerificationPolicy

__version__ = version("swarmauri_provenance_c2pa")
__all__ = [
    "C2paProvenance",
    "C2paTrustPins",
    "C2paTrustStore",
    "C2paVerificationPolicy",
]
