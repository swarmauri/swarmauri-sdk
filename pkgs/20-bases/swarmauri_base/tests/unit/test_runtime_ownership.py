"""Lock the pre-migration wire values and exception ancestry."""

import builtins
from enum import Enum, Flag
from importlib import import_module
from typing import get_args

import pytest

from swarmauri_base.pop.enums import Feature
from swarmauri_base.transports.http_errors import (
    HttpStatusError,
    HttpTransportError,
)

pytestmark = pytest.mark.unit

WIRE_VALUES = {
    "axioms.enums.Property": {
        "NONNEGATIVE": "nonnegative",
        "ZERO_DIAGONAL": "zero_diagonal",
        "SEPARATION": "separation",
        "SYMMETRY": "symmetry",
        "TRIANGLE": "triangle",
        "UNIT_DIAGONAL": "unit_diagonal",
        "UNIT_SEPARATION": "unit_separation",
        "UNIT_RANGE": "unit_range",
        "SIGNED_RANGE": "signed_range",
        "POSITIVE_SEMIDEFINITE": "positive_semidefinite",
    },
    "crypto.enums.JWAAlg": {
        "HS256": "HS256",
        "HS384": "HS384",
        "HS512": "HS512",
        "RS256": "RS256",
        "RS384": "RS384",
        "RS512": "RS512",
        "PS256": "PS256",
        "PS384": "PS384",
        "PS512": "PS512",
        "ES256": "ES256",
        "ES384": "ES384",
        "ES512": "ES512",
        "ES256K": "ES256K",
        "EDDSA": "EdDSA",
        "RSA_OAEP": "RSA-OAEP",
        "RSA_OAEP_256": "RSA-OAEP-256",
        "ECDH_ES": "ECDH-ES",
        "ECDH_ES_X25519_MLKEM768": "ECDH-ES+X25519MLKEM768",
        "DIR": "dir",
        "A128GCM": "A128GCM",
        "A192GCM": "A192GCM",
        "A256GCM": "A256GCM",
    },
    "crypto.enums.KeyType": {
        "SYMMETRIC": "symmetric",
        "RSA": "rsa",
        "EC": "ec",
        "ED25519": "ed25519",
        "X25519": "x25519",
        "MLKEM": "mlkem",
        "X25519_MLKEM768": "x25519-mlkem768",
        "OPAQUE": "opaque",
    },
    "crypto.enums.KeyUse": {
        "ENCRYPT": "encrypt",
        "DECRYPT": "decrypt",
        "SIGN": "sign",
        "VERIFY": "verify",
        "WRAP": "wrap",
        "UNWRAP": "unwrap",
        "ENCAPS": "encaps",
        "DECAPS": "decaps",
    },
    "crypto.enums.KeyState": {
        "ENABLED": "enabled",
        "DISABLED": "disabled",
        "DESTROYED": "destroyed",
    },
    "crypto.enums.ExportPolicy": {
        "NONE": "none",
        "PUBLIC_ONLY": "public_only",
        "SECRET_WHEN_ALLOWED": "secret_when_allowed",
    },
    "key_providers.enums.KeyClass": {
        "symmetric": "sym",
        "asymmetric": "asym",
        "opaque": "opaque",
    },
    "key_providers.enums.KeyAlg": {
        "CHACHA20_POLY1305": "CHACHA20_POLY1305",
        "MLKEM512": "ML-KEM-512",
        "MLKEM768": "ML-KEM-768",
        "MLKEM1024": "ML-KEM-1024",
        "AES256_GCM": "AES256_GCM",
        "ED25519": "ED25519",
        "X25519MLKEM768": "X25519MLKEM768",
        "X25519": "X25519",
        "HMAC_SHA256": "HMAC_SHA256",
        "RSA_OAEP_SHA256": "RSA_OAEP_SHA256",
        "RSA_PSS_SHA256": "RSA_PSS_SHA256",
        "ECDSA_P256_SHA256": "ECDSA_P256_SHA256",
    },
    "mre_crypto.enums.MreMode": {
        "ENC_ONCE_HEADERS": "enc_once_headers",
        "SEALED_PER_RECIPIENT": "sealed_per_recipient",
        "SEALED_CEK_AEAD": "sealed_cek_aead",
    },
    "pipelines.enums.PipelineStatus": {
        "PENDING": "pending",
        "RUNNING": "running",
        "COMPLETED": "completed",
        "FAILED": "failed",
        "STOPPED": "stopped",
    },
    "pop.enums.PoPKind": {
        "WIMSE": "wimse",
        "JWT_DPoP": "jwtpop",
        "CWT": "cwtpop",
        "X509": "x509pop",
    },
    "pop.enums.BindType": {
        "JKT": "jkt",
        "X5T_S256": "x5t#S256",
        "COSE_THUMB": "cose_thumb",
    },
    "pop.enums.Feature": {
        "NONE": 0,
        "NONCE": 1,
        "REPLAY": 2,
        "ATH": 4,
        "MTLS": 8,
    },
    "transports.enums.Protocol": {
        "TCP": 1,
        "UDP": 2,
        "UDS": 3,
        "TLS": 4,
        "QUIC": 5,
        "HTTP1": 6,
        "H2": 7,
        "WS": 8,
        "MTLS": 9,
        "STDIO": 10,
    },
    "transports.enums.IOModel": {"STREAM": 1, "DATAGRAM": 2},
    "transports.enums.Cast": {
        "UNICAST": 1,
        "MULTICAST": 2,
        "BROADCAST": 3,
        "ANYCAST": 4,
    },
    "transports.enums.Feature": {
        "RELIABLE": 1,
        "ORDERED": 2,
        "ENCRYPTED": 3,
        "AUTHENTICATED": 4,
        "MUTUAL_AUTH": 5,
        "LOCAL_ONLY": 6,
        "MULTIPLEX": 7,
        "TERMINATED_AT_SIDECAR": 8,
    },
    "transports.enums.SecurityMode": {
        "NONE": 1,
        "TLS": 2,
        "MTLS": 3,
        "SSH": 4,
        "MESH_MTLS": 5,
    },
    "transports.enums.AddressScheme": {
        "TCP": 1,
        "UDP": 2,
        "UDS": 3,
        "TLS": 4,
        "QUIC": 5,
        "HTTP": 6,
        "HTTPS": 7,
        "H2C": 8,
        "MTLS": 9,
        "STDIO": 10,
    },
}

ERROR_BASES = {
    "crypto.errors.KmsError": "Exception",
    "crypto.errors.NotFound": "KmsError",
    "crypto.errors.Disabled": "KmsError",
    "crypto.errors.PermissionDenied": "KmsError",
    "crypto.errors.UnsupportedAlgorithm": "KmsError",
    "crypto.errors.InvalidState": "KmsError",
    "crypto.errors.IntegrityError": "KmsError",
    "delegation.errors.GrantConflictError": "RuntimeError",
    "evaluators.errors.EvaluationError": "Exception",
    "pop.errors.PoPError": "Exception",
    "pop.errors.PoPParseError": "PoPError",
    "pop.errors.PoPBindingError": "PoPError",
    "pop.errors.PoPVerificationError": "PoPError",
    "run_stores.errors.RunConflictError": "RuntimeError",
    "tasks.errors.TaskConflictError": "RuntimeError",
    "transports.http_errors.HttpTransportError": "Exception",
    "transports.http_errors.HttpRequestError": "HttpTransportError",
    "transports.http_errors.HttpStatusError": "HttpTransportError",
}


@pytest.mark.parametrize("path,expected", WIRE_VALUES.items())
def test_enum_ownership_and_values(path, expected):
    family, _, name = path.split(".")
    module = import_module("swarmauri_base." + family + ".enums")
    cls = getattr(module, name)
    if family in {
        "crypto",
        "key_providers",
        "axioms",
        "mre_crypto",
        "pipelines",
        "pop",
        "transports",
    }:
        owner = import_module(f"swarmauri_values.{family}.enums")
        assert cls is getattr(owner, name)
    else:
        owner = module
    assert cls.__module__ == owner.__name__
    assert issubclass(cls, Enum)
    assert {
        k: member.value for k, member in cls.__members__.items()
    } == expected
    for key, value in expected.items():
        assert cls(value) is cls[key]
    if family == "pop" and name == "Feature":
        assert issubclass(cls, Flag)
    elif family == "transports" or name == "PipelineStatus":
        assert cls.__bases__ == (Enum,)
    else:
        assert cls.__bases__ == (str, Enum)


@pytest.mark.parametrize("path,expected", WIRE_VALUES.items())
def test_vocabulary_matches_wire_format(path, expected):
    family, _, name = path.split(".")
    if name in {"JWAAlg", "Property"} or (
        family == "pop" and name == "Feature"
    ):
        return
    module = import_module("swarmauri_core." + family + ".vocabulary")
    alias = getattr(module, "I" + name + "Value")
    names, values = get_args(alias)
    if family == "transports":
        assert values is int
        assert set(get_args(names)) == set(expected)
    else:
        assert names is str
        assert set(get_args(values)) == set(expected.values())


def test_flag_combination():
    flags = Feature.REPLAY | Feature.ATH
    assert flags.value == 6
    assert Feature(6) == flags
    assert flags & Feature.NONCE == Feature.NONE


@pytest.mark.parametrize("path,parent", ERROR_BASES.items())
def test_exception_ownership_and_inheritance(path, parent):
    owner, name = path.rsplit(".", 1)
    module = import_module("swarmauri_base." + owner)
    cls = getattr(module, name)
    base = getattr(builtins, parent, None) or getattr(module, parent)
    assert cls.__module__ == module.__name__
    assert cls.__bases__ == (base,)
    assert issubclass(cls, Exception)


def test_http_error_retains_response_and_status():
    response = object()
    with pytest.raises(HttpTransportError, match="unavailable") as caught:
        raise HttpStatusError(
            "unavailable", status_code=503, response=response
        )
    assert caught.value.status_code == 503
    assert caught.value.response is response
