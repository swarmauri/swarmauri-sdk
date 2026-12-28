import asyncio
import pytest

from swarmauri_keyprovider_file import FileKeyProvider
from swarmauri_base.key_providers import KeySpec
from swarmauri_base.key_providers.enums import KeyClass, KeyAlg
from swarmauri_base.crypto.enums import ExportPolicy
from swarmauri_base.crypto.enums import KeyUse


@pytest.mark.test
@pytest.mark.perf
def test_key_generation_perf(benchmark, tmp_path):
    provider = FileKeyProvider(tmp_path)
    spec = KeySpec(
        klass=KeyClass.symmetric,
        alg=KeyAlg.AES256_GCM,
        uses=(KeyUse.ENCRYPT,),
        export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
    )

    def create():
        asyncio.run(provider.create_key(spec))

    benchmark(create)
