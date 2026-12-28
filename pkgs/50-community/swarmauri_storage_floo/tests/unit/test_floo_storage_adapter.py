import io
import runpy
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:
    import tomli as tomllib

import pytest
from botocore.exceptions import ClientError

from swarmauri_storage_floo import FlooStorageAdapter


class DummyClient:
    instances = []

    def __init__(self, **kwargs):
        self.kwargs = kwargs
        self.store = {}
        self.buckets = set()
        DummyClient.instances.append(self)

    def upload_fileobj(self, data, bucket, key):
        self.store[(bucket, key)] = data.read()

    def download_fileobj(self, bucket, key, fileobj):
        try:
            fileobj.write(self.store[(bucket, key)])
        except KeyError as exc:
            raise self._missing("NoSuchKey") from exc

    def list_objects_v2(self, Bucket, Prefix="", ContinuationToken=None):
        del ContinuationToken
        contents = [
            {"Key": key}
            for bucket, key in sorted(self.store)
            if bucket == Bucket and key.startswith(Prefix)
        ]
        return {"Contents": contents, "IsTruncated": False}

    def head_bucket(self, Bucket):
        if Bucket not in self.buckets:
            raise self._missing("NoSuchBucket")

    @staticmethod
    def _missing(code):
        return ClientError({"Error": {"Code": code}}, "test")


@pytest.fixture
def fake_boto3(monkeypatch):
    DummyClient.instances.clear()
    monkeypatch.setattr(
        "swarmauri_storage_s3.s3_storage_adapter.boto3.client",
        lambda **kwargs: DummyClient(**kwargs),
    )


@pytest.mark.unit
def test_from_env_named_service(fake_boto3, monkeypatch):
    monkeypatch.setenv("STORAGE_BUCKET_FILES", "app-files-dev")
    monkeypatch.setenv("STORAGE_S3_ENDPOINT_FILES", "https://example.test")
    monkeypatch.setenv("STORAGE_S3_ACCESS_KEY_ID_FILES", "key")
    monkeypatch.setenv("STORAGE_S3_SECRET_ACCESS_KEY_FILES", "secret")
    monkeypatch.setenv("STORAGE_S3_REGION_FILES", "auto")

    adapter = FlooStorageAdapter.from_env("files", prefix="runs")

    kwargs = DummyClient.instances[0].kwargs
    assert kwargs["endpoint_url"] == "https://example.test"
    assert kwargs["region_name"] == "auto"
    assert kwargs["aws_access_key_id"] == "key"
    assert kwargs["aws_secret_access_key"] == "secret"
    config = kwargs["config"]
    assert config.request_checksum_calculation == "when_required"
    assert config.response_checksum_validation == "when_required"
    assert adapter.type == "FlooStorageAdapter"
    assert adapter.root_uri == "floo://app-files-dev/runs/"


@pytest.mark.unit
def test_upload_download_and_iter_prefix(fake_boto3):
    adapter = FlooStorageAdapter(
        bucket="bucket", access_key="key", secret_key="secret"
    )

    uri = adapter.upload("out/foo.txt", io.BytesIO(b"hello"))

    assert uri == "floo://bucket/out/foo.txt"
    assert adapter.download("out/foo.txt").read() == b"hello"
    assert list(adapter.iter_prefix("out")) == ["out/foo.txt"]
    # Defaults from the Floo storage guide.
    kwargs = DummyClient.instances[0].kwargs
    assert kwargs["endpoint_url"] == "https://storage.googleapis.com"
    assert kwargs["region_name"] == "auto"


@pytest.mark.unit
def test_missing_configuration_names_env_vars(fake_boto3, monkeypatch):
    for name in (
        "STORAGE_BUCKET_FILES",
        "STORAGE_S3_ACCESS_KEY_ID_FILES",
        "STORAGE_S3_SECRET_ACCESS_KEY_FILES",
    ):
        monkeypatch.delenv(name, raising=False)

    with pytest.raises(ValueError, match="STORAGE_BUCKET_FILES"):
        FlooStorageAdapter.from_env("files")


@pytest.mark.unit
@pytest.mark.asyncio
async def test_ensure_bucket_never_creates(fake_boto3):
    adapter = FlooStorageAdapter(
        bucket="bucket", access_key="key", secret_key="secret"
    )

    with pytest.raises(FileNotFoundError, match="floo.app.toml"):
        await adapter.ensure_bucket()

    DummyClient.instances[0].buckets.add("bucket")
    await adapter.ensure_bucket()


@pytest.mark.unit
def test_from_uri(fake_boto3, monkeypatch):
    monkeypatch.setenv("STORAGE_S3_ACCESS_KEY_ID_FILES", "key")
    monkeypatch.setenv("STORAGE_S3_SECRET_ACCESS_KEY_FILES", "secret")

    adapter = FlooStorageAdapter.from_uri(
        "floo://demo-bucket/models?service=files"
    )

    assert adapter.root_uri == "floo://demo-bucket/models/"


@pytest.mark.unit
def test_storage_entry_points_declared():
    data = tomllib.loads(Path("pyproject.toml").read_text())

    assert (
        data["project"]["entry-points"]["swarmauri.storage_adapters"][
            "FlooStorageAdapter"
        ]
        == "swarmauri_storage_floo.floo_storage_adapter:FlooStorageAdapter"
    )
    assert (
        data["project"]["entry-points"]["peagen.plugins.storage_adapters"][
            "floo"
        ]
        == "swarmauri_storage_floo.floo_storage_adapter:FlooStorageAdapter"
    )


@pytest.mark.unit
@pytest.mark.parametrize(
    ("example", "output"),
    [
        ("quick_start", ["floo://demo/"]),
        ("usage", ["floo://demo/runs/latest/result.json", '{"status":"ok"}']),
    ],
)
def test_readme_examples(example, output, fake_boto3, monkeypatch, capsys):
    monkeypatch.setenv("STORAGE_BUCKET_FILES", "demo")
    monkeypatch.setenv("STORAGE_S3_ACCESS_KEY_ID_FILES", "key")
    monkeypatch.setenv("STORAGE_S3_SECRET_ACCESS_KEY_FILES", "secret")
    source = Path(__file__).resolve().parents[2] / "docs" / "readme"
    runpy.run_path(str(source / f"{example}.py"))
    assert capsys.readouterr().out.splitlines() == output


@pytest.mark.unit
@pytest.mark.parametrize(
    "options",
    [
        {"endpoint_url": "http://storage.example"},
        {"endpoint_url": "https:///missing-host"},
        {"endpoint_url": "https://user:password@storage.example"},
        {"endpoint_url": "https://storage.example:bad"},
        {"verify": False},
        {"use_ssl": False},
    ],
)
def test_rejects_unsafe_options_before_connecting(fake_boto3, options):
    with pytest.raises(ValueError, match="Floo requires") as error:
        FlooStorageAdapter(
            bucket="b", access_key="a", secret_key="s", **options
        )
    assert "password" not in str(error.value)
    assert not DummyClient.instances


@pytest.mark.unit
def test_environment_cannot_downgrade_tls(fake_boto3, monkeypatch):
    monkeypatch.setenv("STORAGE_S3_ENDPOINT_FILES", "http://storage.example")
    with pytest.raises(ValueError, match="HTTPS"):
        FlooStorageAdapter(
            bucket="b", access_key="a", secret_key="s", service_name="files"
        )
    assert not DummyClient.instances


@pytest.mark.unit
def test_custom_ca_is_forwarded(fake_boto3):
    FlooStorageAdapter(
        bucket="b",
        access_key="a",
        secret_key="s",
        endpoint_url="https://storage.example:8443",
        verify="/etc/floo-ca.pem",
    )
    assert DummyClient.instances[0].kwargs["verify"] == "/etc/floo-ca.pem"


@pytest.mark.unit
@pytest.mark.asyncio
async def test_inherited_s3_operations_with_installed_client():
    from importlib.metadata import distribution

    from botocore.stub import Stubber
    from swarmauri_storage_s3 import S3StorageAdapter

    (entry,) = distribution("swarmauri_storage_s3").entry_points.select(
        group="swarmauri.storage_adapters", name="S3StorageAdapter"
    )
    assert entry.load() is S3StorageAdapter
    assert issubclass(FlooStorageAdapter, S3StorageAdapter)

    adapter = FlooStorageAdapter(
        bucket="demo-bucket",
        prefix="runs",
        access_key="test",
        secret_key="test",
        endpoint_url="https://storage.example.test",
    )
    assert adapter.root_uri == "floo://demo-bucket/runs/"
    obj = {"Bucket": "demo-bucket", "Key": "runs/item.bin"}
    payload = b"abcdef"
    with Stubber(adapter._client) as s3:
        s3.add_response(
            "put_object",
            {},
            dict(obj, Body=payload, ContentType="application/octet-stream"),
        )
        s3.add_response("get_object", {"Body": io.BytesIO(payload)}, obj)
        s3.add_response("head_object", {"ContentLength": len(payload)}, obj)
        s3.add_response(
            "get_object",
            {"Body": io.BytesIO(payload[1:4])},
            dict(obj, Range="bytes=1-3"),
        )
        s3.add_response("delete_object", {}, obj)
        s3.add_client_error(
            "get_object",
            "NoSuchKey",
            http_status_code=404,
            expected_params=obj,
        )
        await adapter.put_bytes(
            "item.bin", payload, "application/octet-stream"
        )
        assert await adapter.get_bytes("item.bin") == payload
        assert await adapter.get_range("item.bin", 1, 3) == b"bcd"
        await adapter.remove_object("item.bin")
        with pytest.raises(FileNotFoundError):
            await adapter.get_bytes("item.bin")
        s3.assert_no_pending_responses()
