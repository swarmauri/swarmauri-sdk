"""Storage adapter for Floo managed file storage.

Floo provisions a private bucket per environment and injects S3-compatible
credentials as ``STORAGE_*`` environment variables (suffixed with the service
name for named services, e.g. ``STORAGE_BUCKET_FILES`` for
``[managed.files]``). This adapter reads those variables and otherwise reuses
the generic S3 adapter, with the checksum settings Floo's S3 interface
requires. See https://getfloo.com/docs/guides/cloud-storage.
"""

from __future__ import annotations

import os
import re
from typing import Literal
from urllib.parse import parse_qs, urlparse

from botocore.exceptions import ClientError
from pydantic import SecretStr

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.storage import StorageAdapterBase
from swarmauri_storage_s3 import S3StorageAdapter

DEFAULT_ENDPOINT = "https://storage.googleapis.com"
DEFAULT_REGION = "auto"


def _env_suffix(service_name: str | None) -> str:
    """Return the env-var suffix for a Floo storage service name."""
    if not service_name or service_name == "default":
        return ""
    return "_" + re.sub(r"[^A-Z0-9]", "_", service_name.upper())


@ComponentBase.register_type(StorageAdapterBase, "FlooStorageAdapter")
class FlooStorageAdapter(S3StorageAdapter):
    """Store and retrieve artifacts in a Floo managed storage bucket."""

    type: Literal["FlooStorageAdapter"] = "FlooStorageAdapter"

    def __init__(
        self,
        bucket: str | None = None,
        *,
        service_name: str | None = None,
        endpoint_url: str | None = None,
        region_name: str | None = None,
        access_key: SecretStr | str | None = None,
        secret_key: SecretStr | str | None = None,
        prefix: str = "",
        config_kwargs: dict | None = None,
        **kwargs,
    ) -> None:
        suffix = _env_suffix(service_name)
        bucket = bucket or os.getenv(f"STORAGE_BUCKET{suffix}")
        access_key = access_key or os.getenv(
            f"STORAGE_S3_ACCESS_KEY_ID{suffix}"
        )
        secret_key = secret_key or os.getenv(
            f"STORAGE_S3_SECRET_ACCESS_KEY{suffix}"
        )
        missing = [
            name
            for name, value in (
                (f"STORAGE_BUCKET{suffix}", bucket),
                (f"STORAGE_S3_ACCESS_KEY_ID{suffix}", access_key),
                (f"STORAGE_S3_SECRET_ACCESS_KEY{suffix}", secret_key),
            )
            if not value
        ]
        if missing:
            raise ValueError(
                "Floo storage is not configured: missing "
                + ", ".join(missing)
                + ". Declare a storage service in floo.app.toml "
                '([managed.files] with type = "storage") and deploy, or '
                "pass bucket/access_key/secret_key explicitly."
            )

        # Floo's S3 interface rejects the optional checksums recent AWS
        # SDKs send by default; only send them when an operation requires
        # them. Requires boto3/botocore >= 1.36.
        endpoint = endpoint_url or os.getenv(
            f"STORAGE_S3_ENDPOINT{suffix}", DEFAULT_ENDPOINT
        )
        try:
            parsed = urlparse(endpoint)
            valid = (
                parsed.scheme == "https"
                and bool(parsed.hostname)
                and parsed.username is None
                and parsed.password is None
                and not parsed.query
                and not parsed.fragment
                and parsed.port != 0
                and not any(char.isspace() for char in endpoint)
            )
        except ValueError:
            valid = False
        if not valid:
            raise ValueError("Floo requires a valid HTTPS storage endpoint")
        verify = kwargs.get("verify")
        if kwargs.get("use_ssl", True) is not True or (
            verify is not None
            and verify is not True
            and not (isinstance(verify, str) and verify.strip())
        ):
            raise ValueError("Floo requires TLS certificate verification")

        config_options = dict(config_kwargs or {})
        config_options.setdefault(
            "request_checksum_calculation", "when_required"
        )
        config_options.setdefault(
            "response_checksum_validation", "when_required"
        )

        super().__init__(
            bucket,
            endpoint_url=endpoint,
            region_name=region_name
            or os.getenv(f"STORAGE_S3_REGION{suffix}", DEFAULT_REGION),
            access_key=access_key,
            secret_key=secret_key,
            prefix=prefix,
            config_kwargs=config_options,
            **kwargs,
        )

    @property
    def root_uri(self) -> str:
        """Return the base ``floo://`` URI for this adapter."""
        base = f"floo://{self._bucket}"
        uri = f"{base}/{self._prefix.rstrip('/')}" if self._prefix else base
        return uri.rstrip("/") + "/"

    async def ensure_bucket(self) -> None:
        """Verify the Floo-provisioned bucket exists; never create one."""
        try:
            self._client.head_bucket(Bucket=self._bucket)
        except ClientError as exc:
            if self._is_missing(exc):
                raise FileNotFoundError(
                    f"Floo storage bucket {self._bucket!r} not found. "
                    "Buckets are provisioned by declaring a storage "
                    "service in floo.app.toml and deploying; they cannot "
                    "be created through the S3 API."
                ) from exc
            raise

    @classmethod
    def from_env(
        cls, service_name: str | None = None, *, prefix: str = ""
    ) -> "FlooStorageAdapter":
        """Build an adapter from the injected ``STORAGE_*`` variables.

        Pass ``service_name`` for a named service (``"files"`` reads the
        ``*_FILES`` variables); omit it for the ``default`` service.
        """
        return cls(service_name=service_name, prefix=prefix)

    @classmethod
    def from_uri(cls, uri: str) -> "FlooStorageAdapter":
        """Instantiate from ``floo://bucket/prefix?service=files``."""
        parsed = urlparse(uri)
        if parsed.scheme != "floo":
            raise ValueError("URI must start with floo://")
        service = parse_qs(parsed.query).get("service", [None])[0]
        return cls(
            bucket=parsed.netloc or None,
            service_name=service,
            prefix=parsed.path.lstrip("/"),
        )
