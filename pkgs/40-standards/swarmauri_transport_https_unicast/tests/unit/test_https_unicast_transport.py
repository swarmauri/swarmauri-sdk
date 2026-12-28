from __future__ import annotations

import base64
import hashlib
import hmac
from datetime import datetime, timedelta, timezone
from ipaddress import ip_address
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:
    import tomli as tomllib

import httpx
import pytest
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from swarmauri_base.ComponentBase import ResourceTypes
from swarmauri_base.DynamicBase import DynamicBase
from swarmauri_base.transports import TransportBase
from swarmauri_base.crypto.enums import JWAAlg
from swarmauri_base.transports.enums import (
    AddressScheme,
    Feature,
    Protocol,
    SecurityMode,
)
from swarmauri_signing_jws import JwsSignerVerifier
from swarmauri_transport_https_unicast import (
    HttpsSecurityPolicy,
    HttpsUnicastTransport,
    http_signature,
)


JWS_KEY = {
    "kind": "raw",
    "key": b"transport-test-secret-32-bytes!!",
    "kid": "body.1",
}


def _self_signed_loopback_cert() -> bytes:
    private_key = rsa.generate_private_key(
        public_exponent=65537, key_size=2048
    )
    subject = x509.Name(
        [x509.NameAttribute(x509.NameOID.COMMON_NAME, "127.0.0.1")]
    )
    now = datetime.now(timezone.utc)
    cert = (
        x509.CertificateBuilder()
        .subject_name(subject)
        .issuer_name(subject)
        .public_key(private_key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(now - timedelta(minutes=1))
        .not_valid_after(now + timedelta(days=1))
        .add_extension(
            x509.BasicConstraints(ca=True, path_length=None), critical=True
        )
        .add_extension(
            x509.SubjectAlternativeName(
                [x509.IPAddress(ip_address("127.0.0.1"))]
            ),
            critical=False,
        )
        .sign(private_key, hashes.SHA256())
    )
    return cert.public_bytes(serialization.Encoding.PEM)


@pytest.mark.unit
def test_component_registration_and_transport_kind() -> None:
    transport = HttpsUnicastTransport()

    assert issubclass(HttpsUnicastTransport, TransportBase)
    assert HttpsUnicastTransport._type == "HttpsUnicastTransport"
    assert transport.type == "HttpsUnicastTransport"
    assert transport.resource == ResourceTypes.TRANSPORT.value
    assert transport.name == "HttpsUnicastTransport"
    assert (
        DynamicBase._registry["TransportBase"]["subtypes"][
            "HttpsUnicastTransport"
        ]
        is HttpsUnicastTransport
    )


@pytest.mark.unit
def test_model_serialization_roundtrip_preserves_component_identity() -> None:
    transport = HttpsUnicastTransport(
        base_url="https://example.test",
        verify=False,
        timeout=3.5,
        trust_env=True,
        security_policy=HttpsSecurityPolicy(
            bearer_token="test-token",
            http_signature_secret="shared-secret",
            request_jws_key={
                "kind": "raw",
                "key": "request-secret",
                "kid": "body.1",
            },
            request_jws_kid="body.1",
            response_jws_key={
                "kind": "raw",
                "key": "response-secret",
                "kid": "body.2",
            },
        ),
        require_response_jws=True,
    )

    restored = HttpsUnicastTransport.model_validate_json(
        transport.model_dump_json()
    )

    assert restored.id == transport.id
    assert restored.type == transport.type
    assert restored.resource == transport.resource
    assert restored.name == transport.name
    assert restored.base_url == transport.base_url
    assert restored.verify is transport.verify
    assert restored.timeout == transport.timeout
    assert restored.trust_env is transport.trust_env
    assert restored.require_response_jws is transport.require_response_jws
    assert restored.httpx_transport is None
    assert restored.security_policy == transport.security_policy


@pytest.mark.unit
def test_supports_https_tls_capabilities() -> None:
    capabilities = HttpsUnicastTransport().supports()

    assert Protocol.HTTP1 in capabilities.protocols
    assert Protocol.TLS in capabilities.protocols
    assert AddressScheme.HTTPS in capabilities.schemes
    assert Feature.ENCRYPTED in capabilities.features
    assert Feature.AUTHENTICATED in capabilities.features
    assert capabilities.security is SecurityMode.TLS


@pytest.mark.unit
def test_cipher_suite_accepts_valid_tls13_ciphers() -> None:
    transport = HttpsUnicastTransport()
    descriptor = transport.cipher_descriptor

    assert descriptor["alg"] == "TLS_AES_256_GCM_SHA384"
    assert transport.allowed_tls_cipher(descriptor["alg"]) is True
    assert transport.allowed_tls_cipher("TLS_AES_128_GCM_SHA256") is True
    assert transport.allowed_tls_cipher("TLS_CHACHA20_POLY1305_SHA256") is True


@pytest.mark.unit
def test_cipher_suite_rejects_invalid_or_legacy_ciphers() -> None:
    transport = HttpsUnicastTransport()

    assert (
        transport.allowed_tls_cipher("TLS_RSA_WITH_AES_128_CBC_SHA") is False
    )
    assert transport.allowed_tls_cipher("AES-256-GCM") is False
    assert transport.allowed_tls_cipher("") is False


@pytest.mark.unit
def test_entry_point_metadata_is_registered() -> None:
    pyproject = tomllib.loads(
        (Path(__file__).resolve().parents[2] / "pyproject.toml").read_text(
            encoding="utf-8"
        )
    )

    assert (
        pyproject["project"]["entry-points"]["swarmauri.transports"][
            "HttpsUnicastTransport"
        ]
        == "swarmauri_transport_https_unicast:HttpsUnicastTransport"
    )


@pytest.mark.unit
def test_http_signature_uses_httpsig_hmac_shape() -> None:
    expected = base64.b64encode(
        hmac.new(b"secret", b"payload", hashlib.sha256).digest()
    ).decode("ascii")

    assert http_signature("secret", b"payload") == expected


@pytest.mark.unit
@pytest.mark.asyncio
async def test_request_applies_security_headers_and_verifies_response_jws() -> (  # noqa: E501
    None
):
    response_body = b'{"ok":true}'
    jws = JwsSignerVerifier()
    response_jws = await jws.sign_compact(
        payload=response_body,
        alg=JWAAlg.HS256,
        key=JWS_KEY,
        kid=JWS_KEY["kid"],
        typ="JWS",
    )

    async def handler(request: httpx.Request) -> httpx.Response:
        request_body = await request.aread()
        assert request.url == httpx.URL("https://example.test/orders")
        assert request.headers["Authorization"] == "Bearer test-token"
        assert request.headers["X-Signature"] == http_signature(
            "shared-secret", request_body
        )
        request_jws = request.headers["X-Body-JWS"]
        verified = await jws.verify_compact(
            request_jws, hmac_keys=[JWS_KEY], alg_allowlist=[JWAAlg.HS256]
        )
        assert verified.payload == request_body
        return httpx.Response(
            200,
            content=response_body,
            headers={"X-Response-JWS": response_jws},
        )

    policy = HttpsSecurityPolicy(
        bearer_token="test-token",
        http_signature_secret="shared-secret",
        request_jws_key=JWS_KEY,
        request_jws_kid=JWS_KEY["kid"],
        response_jws_key=JWS_KEY,
    )
    transport = HttpsUnicastTransport(
        base_url="https://example.test",
        verify=False,
        security_policy=policy,
        require_response_jws=True,
        httpx_transport=httpx.MockTransport(handler),
    )

    status, headers, body = await transport.request(
        "POST", "/orders", body=b"{}"
    )

    assert status == 200
    assert body == response_body
    assert headers["x-response-jws"] == response_jws
    assert transport.last_evidence.response_jws_verified is True
    assert transport.last_evidence.cipher_alg == "TLS_AES_256_GCM_SHA384"


@pytest.mark.unit
@pytest.mark.asyncio
@pytest.mark.parametrize(
    "path",
    [
        "https://attacker.test/collect",
        "//attacker.test/collect",
        "https://user@attacker.test/collect",
        "%68%74%74%70%73%3A%2F%2Fattacker.test/collect",
        "https://example.test:444/collect",
    ],
)
async def test_request_rejects_non_relative_targets(path: str) -> None:
    async def handler(request: httpx.Request) -> httpx.Response:
        pytest.fail(f"unsafe request reached {request.url}")

    transport = HttpsUnicastTransport(
        base_url="https://example.test",
        security_policy=HttpsSecurityPolicy(bearer_token="test-token"),
        httpx_transport=httpx.MockTransport(handler),
    )

    with pytest.raises(ValueError, match="path must be relative"):
        await transport.request("POST", path, body=b"secret")


@pytest.mark.unit
@pytest.mark.asyncio
async def test_request_rejects_redirect_following() -> None:
    async def handler(request: httpx.Request) -> httpx.Response:
        pytest.fail(f"redirecting request reached {request.url}")

    transport = HttpsUnicastTransport(
        base_url="https://example.test",
        security_policy=HttpsSecurityPolicy(bearer_token="test-token"),
        httpx_transport=httpx.MockTransport(handler),
    )

    with pytest.raises(ValueError, match="redirect following"):
        await transport.request(
            "POST", "/orders", body=b"secret", follow_redirects=True
        )


@pytest.mark.unit
@pytest.mark.asyncio
async def test_request_rejects_client_origin_override() -> None:
    async def handler(request: httpx.Request) -> httpx.Response:
        pytest.fail(f"overridden origin reached {request.url}")

    transport = HttpsUnicastTransport(
        base_url="https://example.test",
        security_policy=HttpsSecurityPolicy(bearer_token="test-token"),
        httpx_transport=httpx.MockTransport(handler),
    )

    async with transport.client(base_url="https://attacker.test"):
        with pytest.raises(ValueError, match="configured origin"):
            await transport.request("POST", "/orders", body=b"secret")


@pytest.mark.unit
@pytest.mark.asyncio
async def test_certificate_preflight_verifies_x509_trust_root() -> None:
    cert_pem = _self_signed_loopback_cert()
    transport = HttpsUnicastTransport()

    result = await transport.verify_certificate(
        cert_pem, trust_roots=[cert_pem]
    )

    assert result["valid"] is True
    assert result["subject"] == "CN=127.0.0.1"
    assert transport.last_evidence.certificate_valid is True
