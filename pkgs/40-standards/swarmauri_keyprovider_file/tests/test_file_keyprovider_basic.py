import json
import os
from cryptography.exceptions import InvalidTag
import pytest

from swarmauri_keyprovider_file import FileKeyProvider
from swarmauri_base.key_providers import KeySpec
from swarmauri_base.key_providers.enums import KeyClass, KeyAlg
from swarmauri_base.crypto.enums import ExportPolicy
from swarmauri_base.crypto.enums import KeyUse, KeyType


@pytest.mark.asyncio
@pytest.mark.test
@pytest.mark.unit
async def test_create_and_get(tmp_path):
    provider = FileKeyProvider(tmp_path)
    spec = KeySpec(
        klass=KeyClass.symmetric,
        alg=KeyAlg.AES256_GCM,
        uses=(KeyUse.ENCRYPT,),
        export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
        encoding="PEM",
        private_format="PKCS8",
        public_format="SubjectPublicKeyInfo",
        encryption="NoEncryption",
    )
    ref = await provider.create_key(spec)
    fetched = await provider.get_key(ref.kid, include_secret=True)
    assert fetched.material is not None
    assert fetched.kid == ref.kid


@pytest.mark.asyncio
@pytest.mark.unit
async def test_create_ed25519_with_formats(tmp_path):
    provider = FileKeyProvider(tmp_path)
    spec = KeySpec(
        klass=KeyClass.asymmetric,
        alg=KeyAlg.ED25519,
        uses=(KeyUse.SIGN,),
        export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
        encoding="PEM",
        private_format="PKCS8",
        public_format="SubjectPublicKeyInfo",
        encryption="NoEncryption",
    )
    ref = await provider.create_key(spec)
    priv_path = tmp_path / "keys" / ref.kid / "v1" / "private.pem"
    assert priv_path.read_text().startswith("-----BEGIN PRIVATE KEY-----")


@pytest.mark.asyncio
@pytest.mark.unit
async def test_create_x25519_mlkem768(tmp_path):
    provider = FileKeyProvider(tmp_path, hybrid_storage_key=os.urandom(32))
    spec = KeySpec(
        klass=KeyClass.asymmetric,
        alg=KeyAlg.X25519MLKEM768,
        uses=(KeyUse.ENCRYPT, KeyUse.DECRYPT),
        export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
    )
    ref = await provider.create_key(spec)
    assert ref.key_type == KeyType.X25519_MLKEM768
    assert ref.tags["alg"] == KeyAlg.X25519MLKEM768.value
    public_payload = json.loads(ref.public.decode("utf-8"))
    assert public_payload["kty"] == "X25519+ML-KEM-768"
    fetched = await provider.get_key(ref.kid, include_secret=True)
    assert fetched.material is not None
    secret_payload = json.loads(fetched.material.decode("utf-8"))
    assert secret_payload["mlkem768"]["secret"]


@pytest.mark.asyncio
@pytest.mark.unit
async def test_import_and_rotate_x25519_mlkem768(tmp_path):
    source = FileKeyProvider(
        tmp_path / "src", hybrid_storage_key=os.urandom(32)
    )
    spec = KeySpec(
        klass=KeyClass.asymmetric,
        alg=KeyAlg.X25519MLKEM768,
        uses=(KeyUse.ENCRYPT, KeyUse.DECRYPT),
        export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
    )
    created = await source.create_key(spec)
    material_ref = await source.get_key(created.kid, include_secret=True)

    importer = FileKeyProvider(
        tmp_path / "dst", hybrid_storage_key=os.urandom(32)
    )
    imported = await importer.import_key(
        spec,
        material_ref.material,
        public=material_ref.public,
    )
    assert imported.tags["alg"] == KeyAlg.X25519MLKEM768.value
    assert imported.key_type == KeyType.X25519_MLKEM768
    assert imported.tags.get("imported")

    rotated = await importer.rotate_key(imported.kid)
    assert rotated.version == 2
    assert rotated.key_type == KeyType.X25519_MLKEM768
    jwk = await importer.get_public_jwk(imported.kid)
    assert jwk["kty"] == "X25519+ML-KEM-768"

    for version, expected in [(1, imported), (2, rotated)]:
        stored = await importer.get_key(
            imported.kid, version, include_secret=True
        )
        assert stored.material == expected.material
        path = (
            tmp_path
            / "dst"
            / "keys"
            / imported.kid
            / f"v{version}"
            / "private.pem"
        )
        assert expected.material not in path.read_bytes()


@pytest.mark.asyncio
@pytest.mark.unit
async def test_hybrid_storage_requires_key_and_authenticates_file(tmp_path):
    spec = KeySpec(
        klass=KeyClass.asymmetric,
        alg=KeyAlg.X25519MLKEM768,
        uses=(KeyUse.ENCRYPT, KeyUse.DECRYPT),
        export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
    )
    without_key = FileKeyProvider(tmp_path)
    with pytest.raises(ValueError, match="hybrid_storage_key"):
        await without_key.create_key(spec)
    assert not list((tmp_path / "keys").iterdir())
    key = os.urandom(32)
    provider = FileKeyProvider(tmp_path, hybrid_storage_key=key)
    created = await provider.create_key(spec)
    path = tmp_path / "keys" / created.kid / "v1" / "private.pem"
    encrypted = path.read_bytes()
    assert created.material not in encrypted
    if os.name == "posix":
        assert path.stat().st_mode & 0o077 == 0
        assert path.parent.stat().st_mode & 0o077 == 0
    public_only = await without_key.get_key(created.kid)
    assert (
        public_only.public == created.public and public_only.material is None
    )
    with pytest.raises(ValueError, match="hybrid_storage_key"):
        await without_key.rotate_key(created.kid)
    assert await provider.list_versions(created.kid) == (1,)
    reopened = FileKeyProvider(tmp_path, hybrid_storage_key=key)
    assert (
        await reopened.get_key(created.kid, include_secret=True)
    ).material == created.material
    wrong = FileKeyProvider(tmp_path, hybrid_storage_key=os.urandom(32))
    with pytest.raises(InvalidTag):
        await wrong.get_key(created.kid, include_secret=True)
    public_path = path.with_name("public.pem")
    public_path.write_bytes(created.public + b" ")
    with pytest.raises(InvalidTag):
        await reopened.get_key(created.kid, include_secret=True)
    public_path.write_bytes(created.public)
    path.write_bytes(encrypted[:-1] + bytes([encrypted[-1] ^ 1]))
    with pytest.raises(InvalidTag):
        await reopened.get_key(created.kid, include_secret=True)
    path.write_bytes(created.material)
    with pytest.raises(ValueError, match="encrypted hybrid"):
        await reopened.get_key(created.kid, include_secret=True)


@pytest.mark.unit
def test_invalid_hybrid_storage_key_is_rejected(tmp_path):
    with pytest.raises(ValueError, match="32 bytes"):
        FileKeyProvider(tmp_path, hybrid_storage_key=b"too short")


@pytest.mark.asyncio
@pytest.mark.unit
async def test_unsafe_key_ids_cannot_escape_key_store(tmp_path):
    provider = FileKeyProvider(tmp_path)
    outside = tmp_path / "outside"
    outside.mkdir()
    marker = outside / "marker"
    marker.write_text("preserve")
    unsafe_kids = (
        "../outside",
        str(outside),
        r"..\outside",
        "%2e%2e%2foutside",
        "A" * 32,
        "a" * 31,
    )

    for kid in unsafe_kids:
        for operation in (
            provider.destroy_key,
            provider.get_key,
            provider.rotate_key,
            provider.list_versions,
            provider.get_public_jwk,
        ):
            with pytest.raises(ValueError, match="32-character lowercase"):
                await operation(kid)
            assert marker.read_text() == "preserve"


@pytest.mark.asyncio
@pytest.mark.unit
async def test_symlink_key_directory_is_rejected(tmp_path):
    provider = FileKeyProvider(tmp_path)
    outside = tmp_path / "outside"
    outside.mkdir()
    marker = outside / "marker"
    marker.write_text("preserve")
    kid = "a" * 32
    key_dir = tmp_path / "keys" / kid
    try:
        key_dir.symlink_to(outside, target_is_directory=True)
    except OSError as exc:
        pytest.skip(f"symlinks unavailable: {exc}")

    for operation in (provider.destroy_key, provider.get_key):
        with pytest.raises(ValueError, match="must not be a symlink"):
            await operation(kid)
        assert marker.read_text() == "preserve"


@pytest.mark.asyncio
@pytest.mark.unit
async def test_unsafe_version_cannot_escape_key_store(tmp_path):
    provider = FileKeyProvider(tmp_path)
    spec = KeySpec(
        klass=KeyClass.symmetric,
        alg=KeyAlg.AES256_GCM,
        uses=(KeyUse.ENCRYPT,),
        export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
    )
    ref = await provider.create_key(spec)
    outside = tmp_path / "outside"
    outside.mkdir()
    marker = outside / "marker"
    marker.write_text("preserve")

    for operation in (provider.destroy_key, provider.get_key):
        with pytest.raises(ValueError, match="positive integer"):
            await operation(ref.kid, "1/../../../outside")
        assert marker.read_text() == "preserve"


@pytest.mark.asyncio
@pytest.mark.unit
async def test_generated_key_id_remains_usable(tmp_path):
    provider = FileKeyProvider(tmp_path)
    spec = KeySpec(
        klass=KeyClass.symmetric,
        alg=KeyAlg.AES256_GCM,
        uses=(KeyUse.ENCRYPT,),
        export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
    )

    ref = await provider.create_key(spec)

    assert len(ref.kid) == 32
    assert set(ref.kid) <= set("0123456789abcdef")
    assert (await provider.get_key(ref.kid)).kid == ref.kid
