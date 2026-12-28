import asyncio
from tempfile import TemporaryDirectory

from swarmauri_keyprovider_file import FileKeyProvider
from swarmauri_base.crypto.enums import ExportPolicy
from swarmauri_base.key_providers.enums import KeyAlg, KeyClass
from swarmauri_base.key_providers import KeySpec
from swarmauri_base.crypto.enums import KeyUse


async def run_example() -> str:
    """Persist a symmetric key on disk using FileKeyProvider."""
    with TemporaryDirectory() as tmp:
        provider = FileKeyProvider(tmp)
        spec = KeySpec(
            klass=KeyClass.symmetric,
            alg=KeyAlg.AES256_GCM,
            uses=(KeyUse.ENCRYPT,),
            export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
        )
        created = await provider.create_key(spec)
        provider2 = FileKeyProvider(tmp)
        loaded = await provider2.get_key(created.kid, include_secret=True)
        assert loaded.material == created.material
        return loaded.kid


if __name__ == "__main__":
    print(asyncio.run(run_example()))
