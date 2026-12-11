# swarmauri_storage_floo

<p align="center">
    <a href="https://github.com/swarmauri/swarmauri-sdk">
        <img src="https://raw.githubusercontent.com/swarmauri/swarmauri-sdk/3d4d1cfa949399d7019ae9d8f296afba773dfb7f/assets/swarmauri.brand.theme.svg" alt="Swarmauri SDK" width="300"/></a>
</p>
<p align="center">
    <a href="https://pepy.tech/project/swarmauri_storage_floo/">
        <img src="https://static.pepy.tech/badge/swarmauri_storage_floo/month" alt="PyPI - Downloads"/></a>
    <a href="https://github.com/swarmauri/swarmauri-sdk/blob/master/pkgs/50-community/swarmauri_storage_floo/README.md">
        <img alt="Repository README hits" src="https://hits.sh/github.com/swarmauri/swarmauri-sdk/pkgs/50-community/swarmauri_storage_floo/README.md.svg?label=README%20hits"/></a>
    <a href="https://pypi.org/project/swarmauri_storage_floo/">
        <img alt="PyPI - Python Version" src="https://img.shields.io/pypi/pyversions/swarmauri_storage_floo"/></a>
    <a href="https://pypi.org/project/swarmauri_storage_floo/">
        <img alt="PyPI - License" src="https://img.shields.io/pypi/l/swarmauri_storage_floo"/></a>
    <a href="https://pypi.org/project/swarmauri_storage_floo/">
        <img alt="PyPI - swarmauri_storage_floo" src="https://img.shields.io/pypi/v/swarmauri_storage_floo?label=swarmauri_storage_floo&color=green"/></a>
</p>

Floo managed file storage adapter for SwarmauriSDK. Floo runs agents' web
apps in production with managed Postgres, sign-in, scheduled jobs, and file
storage; declaring a storage service in `floo.app.toml` provisions a private
bucket per environment and injects S3-compatible credentials as `STORAGE_*`
environment variables. This package implements the Swarmauri storage
interface against that bucket. See the
[Floo storage guide](https://getfloo.com/docs/guides/cloud-storage).

## Features

- Reads the injected `STORAGE_*` variables, including the suffixed form for
  named services (`STORAGE_BUCKET_FILES` for `[managed.files]`).
- Reuses the generic S3 adapter (`swarmauri_storage_s3`) for upload,
  download, directory sync, prefix listing, byte and range access.
- Applies the `when_required` checksum settings Floo's S3 interface needs
  (boto3/botocore >= 1.36).
- `floo://bucket/prefix` root URIs and `from_env()` / `from_uri()`
  constructors; `ensure_bucket()` verifies the provisioned bucket instead
  of trying to create one.
- Discoverable `swarmauri.storage_adapters` and
  `peagen.plugins.storage_adapters` entry points.

## Installation

Install with `uv`:

```bash
uv add swarmauri_storage_floo
```

Install with `pip`:

```bash
python -m pip install swarmauri_storage_floo
```

Python 3.10 through 3.14 is supported.

## Usage

Declare storage in your Floo app and deploy:

```toml
[managed.files]
type = "storage"
```

The deploy injects `STORAGE_BUCKET_FILES`, `STORAGE_S3_ENDPOINT_FILES`,
`STORAGE_S3_ACCESS_KEY_ID_FILES`, `STORAGE_S3_SECRET_ACCESS_KEY_FILES`, and
`STORAGE_S3_REGION_FILES` into the app environment. Then:

```python
from swarmauri_storage_floo import FlooStorageAdapter

adapter = FlooStorageAdapter.from_env("files")
uri = adapter.put_blob("latest/result.json", b'{"status":"ok"}')
payload = adapter.get_blob("latest/result.json")

print(uri)      # floo://<bucket>/latest/result.json
print(payload)
```

Omit the service name for a service named `default`, whose variables are
unsuffixed (`STORAGE_BUCKET`, `STORAGE_S3_ENDPOINT`, and so on). Bucket and
credentials can also be passed explicitly to the constructor, and
`FlooStorageAdapter.from_uri("floo://bucket/prefix?service=files")` builds
an adapter from a URI plus the injected credentials.

Dev and prod use separate Floo buckets and keys, so the same code reads the
right bucket in each environment. Buckets are provisioned by Floo at deploy
time; this adapter never creates or deletes them.

## License

Apache-2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
