"""Purpose-separated C2PA trust and pinned PEM cache."""

import asyncio
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from tempfile import NamedTemporaryFile

from cryptography import x509
from cryptography.hazmat.primitives.serialization import Encoding
from swarmauri_standard.records.provenance import VerificationPolicy
from swarmauri_core.transports import IHttpClient

_BASE = "https://raw.githubusercontent.com/c2pa-org/conformance-public/main/trust-list/"
_LIMIT = 2 * 1024 * 1024


@dataclass(frozen=True, kw_only=True)
class C2paTrustPins:
    """Approve both PEM files together, out of band."""

    manifest: str
    tsa: str
    expires: datetime

    def __post_init__(self):
        for pin in (self.manifest, self.tsa):
            if len(pin) != 64 or bytes.fromhex(pin).hex() != pin:
                raise ValueError("Expected lowercase SHA-256 hex")
        if self.expires.utcoffset() is None:
            raise ValueError("Expiry must include a time zone")


# 2026-12-21 LoTE sequences 9 and 6. Use the earlier NextUpdate.
OFFICIAL_PINS = C2paTrustPins(
    manifest="95df1be27ad4a45f498855baadd2050de1e3e0aa04ed2a23fc3ff79c60fa4ca3",
    tsa="619fc492f0784279d4b13894fadba0ff3c37b734e3d80e28e84774acd332b938",
    expires=datetime(2027, 3, 21, 14, 59, 47, tzinfo=timezone.utc),
)


class C2paVerificationPolicy(VerificationPolicy):
    """Keep timestamp authorities out of the manifest trust set."""

    tsa_anchors: str
    expires: datetime

    def to_payload(self):
        return {
            **super().to_payload(),
            "tsa_anchors": self.tsa_anchors,
            "expires": self.expires,
        }

    def model_post_init(self, context):
        super().model_post_init(context)
        if not self.trust_anchors.strip() or not self.tsa_anchors.strip():
            raise ValueError("Both anchor sets are required")
        if self.expires.utcoffset() is None:
            raise ValueError("Expiry must include a time zone")


class C2paTrustStore:
    """Use a caller-owned transport or read verified files offline."""

    def __init__(
        self,
        cache_dir: Path,
        *,
        client: IHttpClient | None = None,
        pins: C2paTrustPins = OFFICIAL_PINS,
        refresh_seconds: int = 86400,
    ):
        if refresh_seconds < 0:
            raise ValueError("Refresh interval must be nonnegative")
        self.cache_dir = Path(cache_dir)
        self.client = client
        self.pins = pins
        self.refresh_seconds = refresh_seconds

    async def _download(self, name: str) -> bytes:
        if self.client is None:
            raise ValueError(
                "An HTTP client is required to refresh trust lists"
            )
        data = bytearray()
        async with asyncio.timeout(30):
            async with self.client.astream(
                "GET", _BASE + name, follow_redirects=False
            ) as response:
                if response.status_code != 200:
                    raise ValueError(
                        f"Trust list HTTP status {response.status_code}"
                    )
                async for block in response.aiter_bytes():
                    if len(data) + len(block) > _LIMIT:
                        raise ValueError("Trust list too large")
                    data.extend(block)
        return bytes(data)

    async def _load(
        self, name: str, pin: str, offline: bool, refresh: bool
    ) -> str:
        path = self.cache_dir / (pin + ".pem")
        cached = False
        try:
            age = time.time() - path.stat().st_mtime
            cached = offline or (
                not refresh and 0 <= age < self.refresh_seconds
            )
        except FileNotFoundError:
            if offline:
                raise
        if cached:
            with path.open("rb") as stream:
                data = stream.read(_LIMIT + 1)
        else:
            data = await self._download(name)
        if len(data) > _LIMIT or sha256(data).hexdigest() != pin:
            raise ValueError(f"Unapproved SHA-256 for {name}")
        certs = x509.load_pem_x509_certificates(data)
        if not certs:
            raise ValueError("Empty trust list")
        if not cached:
            self.cache_dir.mkdir(parents=True, exist_ok=True)
            tmp = NamedTemporaryFile(dir=self.cache_dir, delete=False)
            tmp_path = Path(tmp.name)
            try:
                with tmp:
                    tmp.write(data)
                tmp_path.replace(path)
            finally:
                tmp_path.unlink(missing_ok=True)
        return "".join(
            c.public_bytes(Encoding.PEM).decode("ascii") for c in certs
        )

    async def verification_policy(
        self, *, offline: bool = False, refresh: bool = False
    ) -> C2paVerificationPolicy:
        if offline and refresh:
            raise ValueError("Cannot refresh offline")
        if datetime.now(timezone.utc) >= self.pins.expires:
            raise ValueError("Expired trust list pins")
        manifest = await self._load(
            "C2PA-TRUST-LIST.pem", self.pins.manifest, offline, refresh
        )
        tsa = await self._load(
            "C2PA-TSA-TRUST-LIST.pem", self.pins.tsa, offline, refresh
        )
        return C2paVerificationPolicy(
            trust_anchors=manifest, tsa_anchors=tsa, expires=self.pins.expires
        )
