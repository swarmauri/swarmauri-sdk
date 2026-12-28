"""PDF signer built on top of the CMS signer implementation."""

from __future__ import annotations

import json
from collections.abc import Iterable, Mapping, Sequence

from swarmauri_base import register_type
from swarmauri_base.signing.SigningBase import SigningBase
from swarmauri_core.crypto.types import Alg
from swarmauri_core.crypto import ICryptoKeyRef
from swarmauri_core.key_providers.IKeyProvider import IKeyProvider
from swarmauri_core.signing.ISigning import Canon, Envelope, StreamLike
from swarmauri_core.signing import ISignature
from swarmauri_standard.records.signing import Signature
from swarmauri_signing_cms import CMSSigner


def _canon_json(obj: Mapping[str, object]) -> bytes:
    return json.dumps(
        obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")


def _adapt_signature(
    sig: ISignature, *, payload_kind: str, pdf_meta: Mapping[str, object]
) -> ISignature:
    meta = {}
    if sig.meta:
        meta.update(dict(sig.meta))
    meta.update(pdf_meta)
    meta["payload_kind"] = payload_kind
    return Signature(
        kid=sig.kid,
        version=sig.version,
        format="pdf-cms",
        mode=sig.mode,
        alg=sig.alg,
        artifact=sig.artifact,
        hash_alg=sig.hash_alg,
        cert_chain_der=sig.cert_chain_der,
        headers=sig.headers,
        meta=meta,
        ts=sig.ts,
        sig=sig.sig,
        chain=sig.chain,
    )


def _pdf_meta(opts: Mapping[str, object] | None) -> Mapping[str, object]:
    if not opts:
        return {"attached": True, "pdf": {}}
    pdf_info = dict(opts.get("pdf", {}) or {})
    attached = bool(opts.get("attached", True))
    pdf_info.setdefault("reason", opts.get("reason"))
    pdf_info.setdefault("location", opts.get("location"))
    pdf_info.setdefault("contact", opts.get("contact"))
    return {
        "attached": attached,
        "pdf": {k: v for k, v in pdf_info.items() if v is not None},
    }


def _ensure_bytes(data: bytes | bytearray | memoryview | str) -> bytes:
    if isinstance(data, (bytes, bytearray, memoryview)):
        return bytes(data)
    if isinstance(data, str):
        return data.encode("utf-8")
    raise TypeError("PDF payloads must be bytes or str")


@register_type(resource_type=SigningBase)
class PDFSigner(SigningBase):
    """High-level PDF signer that leverages the CMS signer for cryptography."""

    def __init__(self, key_provider: IKeyProvider | None = None) -> None:
        self._cms = CMSSigner(key_provider=key_provider)

    def set_key_provider(self, provider: IKeyProvider) -> None:
        self._cms.set_key_provider(provider)

    # ------------------------------------------------------------------
    def supports(
        self, key_ref: str | None = None
    ) -> Mapping[str, Iterable[str]]:
        base_caps = {
            "signs": ("bytes", "digest", "envelope", "stream"),
            "verifies": ("bytes", "digest", "envelope", "stream"),
            "envelopes": ("pdf", "structured-json"),
            "algs": ("SHA256", "SHA384", "SHA512"),
            "canons": ("pdf", "json"),
            "features": ("attached", "visual", "timestamp_optional"),
            "status": ("beta",),
        }
        if key_ref is None:
            return base_caps
        return {**base_caps, "key_refs": (key_ref,)}

    # ------------------------------------------------------------------
    async def sign_bytes(
        self,
        key: ICryptoKeyRef,
        payload: bytes,
        *,
        alg: Alg | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> Sequence[ISignature]:
        pdf_opts = dict(opts or {})
        pdf_opts.setdefault("attached", True)
        cms_sigs = await self._cms.sign_bytes(
            key, _ensure_bytes(payload), alg=alg, opts=pdf_opts
        )
        pdf_meta = _pdf_meta(pdf_opts)
        return [
            _adapt_signature(sig, payload_kind="bytes", pdf_meta=pdf_meta)
            for sig in cms_sigs
        ]

    async def sign_digest(
        self,
        key: ICryptoKeyRef,
        digest: bytes,
        *,
        alg: Alg | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> Sequence[ISignature]:
        pdf_opts = dict(opts or {})
        pdf_opts.setdefault("attached", True)
        cms_sigs = await self._cms.sign_digest(
            key, digest, alg=alg, opts=pdf_opts
        )
        pdf_meta = _pdf_meta(pdf_opts)
        return [
            _adapt_signature(sig, payload_kind="digest", pdf_meta=pdf_meta)
            for sig in cms_sigs
        ]

    async def sign_stream(
        self,
        key: ICryptoKeyRef,
        payload: StreamLike,
        *,
        alg: Alg | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> Sequence[ISignature]:
        pdf_opts = dict(opts or {})
        pdf_opts.setdefault("attached", True)
        cms_sigs = await self._cms.sign_stream(
            key, payload, alg=alg, opts=pdf_opts
        )
        pdf_meta = _pdf_meta(pdf_opts)
        return [
            _adapt_signature(sig, payload_kind="stream", pdf_meta=pdf_meta)
            for sig in cms_sigs
        ]

    async def sign_envelope(
        self,
        key: ICryptoKeyRef,
        env: Envelope,
        *,
        alg: Alg | None = None,
        canon: Canon | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> Sequence[ISignature]:
        canonical = await self.canonicalize_envelope(
            env, canon=canon, opts=opts
        )
        pdf_opts = dict(opts or {})
        pdf_opts.setdefault("attached", True)
        cms_sigs = await self._cms.sign_bytes(
            key, canonical, alg=alg, opts=pdf_opts
        )
        pdf_meta = _pdf_meta(pdf_opts)
        return [
            _adapt_signature(sig, payload_kind="envelope", pdf_meta=pdf_meta)
            for sig in cms_sigs
        ]

    # ------------------------------------------------------------------
    async def verify_bytes(
        self,
        payload: bytes,
        signatures: Sequence[ISignature],
        *,
        require: Mapping[str, object] | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> bool:
        return await self._cms.verify_bytes(
            _ensure_bytes(payload), signatures, require=require, opts=opts
        )

    async def verify_digest(
        self,
        digest: bytes,
        signatures: Sequence[ISignature],
        *,
        require: Mapping[str, object] | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> bool:
        return await self._cms.verify_digest(
            digest, signatures, require=require, opts=opts
        )

    async def verify_stream(
        self,
        payload: StreamLike,
        signatures: Sequence[ISignature],
        *,
        require: Mapping[str, object] | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> bool:
        return await self._cms.verify_stream(
            payload, signatures, require=require, opts=opts
        )

    async def verify_envelope(
        self,
        env: Envelope,
        signatures: Sequence[ISignature],
        *,
        canon: Canon | None = None,
        require: Mapping[str, object] | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> bool:
        canonical = await self.canonicalize_envelope(
            env, canon=canon, opts=opts
        )
        return await self._cms.verify_envelope(
            canonical,
            signatures,
            canon="raw",
            require=require,
            opts=opts,
        )

    # ------------------------------------------------------------------
    async def canonicalize_envelope(
        self,
        env: Envelope,
        *,
        canon: Canon | None = None,
        opts: Mapping[str, object] | None = None,
    ) -> bytes:
        if canon in (None, "pdf"):
            if isinstance(env, (bytes, bytearray)):
                return bytes(env)
            raise TypeError("PDF envelopes require bytes payloads")
        if canon == "json":
            if isinstance(env, Mapping):
                return _canon_json(env)
            raise TypeError(
                "json canon expects mapping envelope for PDFSigner"
            )
        raise ValueError(f"Unsupported canon for PDFSigner: {canon}")
