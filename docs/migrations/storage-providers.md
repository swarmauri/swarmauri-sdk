# Storage provider placement

## GitHub package changes

The retired `swarmauri_storage_github` stub generated `github://` strings without storing bytes. A string from that adapter cannot recover an artifact. Locate the original bytes before selecting a storage backend.

[GitHub Release storage](../../pkgs/50-community/swarmauri_storage_github_release) moved from layer 40 to layer 50. Its distribution, import, `ghrel://` addresses and both discovery entry points remain unchanged. Update checkout paths in local build scripts. The facade now lists `GithubReleaseStorageAdapter` in its community registry.

```python
from swarmauri_storage_github_release import GithubReleaseStorageAdapter
```

Construction looks up the release and can create one. Uploading to an existing key replaces an asset. Use a dedicated test release for integration checks.

## Object storage packages

MinIO, S3 and S3FS moved to `50-community`. Checkout consumers should change the layer directory in local paths. The distributions, Python imports and discovery names remain the same. All three now have second-class facade registrations.

| Package | Layer | Reason |
| --- | --- | --- |
| [minio](../../pkgs/50-community/swarmauri_storage_minio) | 50 | Instantiates the MinIO SDK client and handles MinIO SDK errors. |
| [s3](../../pkgs/50-community/swarmauri_storage_s3) | 50 | Uses boto3, botocore and AWS credential conventions. Custom endpoints also support compatible providers. |
| [s3fs](../../pkgs/50-community/swarmauri_storage_s3fs) | 50 | Specializes in the s3fs client and S3 configuration. |
| [s3_over_sftp](../../pkgs/40-standards/swarmauri_storage_s3_over_sftp) | 40 | Maps buckets to directories using Paramiko and SFTP. It needs no S3 service. |
| [webdav](../../pkgs/40-standards/swarmauri_storage_webdav) | 40 | Implements WebDAV methods over HTTP for different servers. |
| [file](../../pkgs/40-standards/swarmauri_storage_file) | 40 | Local filesystem implementation. |
| [memory](../../pkgs/40-standards/swarmauri_storage_memory) | 40 | In-process reference implementation. |

[Floo](../../pkgs/50-community/swarmauri_storage_floo) continues to subclass `swarmauri_storage_s3.S3StorageAdapter`. It inherits object operations and supplies managed bucket checks and `floo://` addresses. Run the Floo suite with `uv run --directory pkgs/50-community/swarmauri_storage_floo --package swarmauri_storage_floo pytest` to exercise this integration without cloud credentials.

## Image hosting

Use `swarmauri_storage_imgbb.ImgBBStorage` for the former ImgBB utilities in `swarmauri_standard.utils` and `swarmauri_utils_image`. Construct the provider once with `ImgBBStorage(api_key=key)` and use the following methods.

| Former function | Replacement |
| --- | --- |
| `base64_to_img_url` | `storage.upload_base64(data).url` |
| `file_path_to_img_url` | `storage.upload_file(path).url` |
| `in_memory_img_to_img_url` | `storage.upload_image(image).url` |

The new `swarmauri.image_storage` entry point returns a provider implementing `IImageStorage`. Uploads return a receipt with a public URL, a provider identifier and the requested lifetime. Keep originals in keyed storage for later reads and deletion.
