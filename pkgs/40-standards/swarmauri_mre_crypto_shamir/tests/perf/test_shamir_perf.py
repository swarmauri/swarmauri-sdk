import asyncio
import pytest
from swarmauri_standard.records.crypto import CryptoKeyRef
from swarmauri_base.crypto.enums import KeyType, KeyUse, ExportPolicy

from swarmauri_mre_crypto_shamir import ShamirMreCrypto


@pytest.mark.perf
def test_encrypt_perf(benchmark):
    crypto = ShamirMreCrypto()
    recips = [
        CryptoKeyRef(
            "r1",
            1,
            KeyType.SYMMETRIC,
            (KeyUse.ENCRYPT,),
            ExportPolicy.PUBLIC_ONLY,
        ),
        CryptoKeyRef(
            "r2",
            1,
            KeyType.SYMMETRIC,
            (KeyUse.ENCRYPT,),
            ExportPolicy.PUBLIC_ONLY,
        ),
        CryptoKeyRef(
            "r3",
            1,
            KeyType.SYMMETRIC,
            (KeyUse.ENCRYPT,),
            ExportPolicy.PUBLIC_ONLY,
        ),
    ]

    async def _enc():
        await crypto.encrypt_for_many(recips, b"perf", opts={"threshold_k": 2})

    benchmark(lambda: asyncio.run(_enc()))
