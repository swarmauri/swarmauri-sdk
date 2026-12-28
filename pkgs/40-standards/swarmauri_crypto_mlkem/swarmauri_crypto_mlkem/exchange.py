"""ML-KEM-768 and ephemeral hybrid exchange. SSH uses string contents here."""

from hashlib import sha256

from cryptography.hazmat.primitives.asymmetric.mlkem import (
    MLKEM768PrivateKey,
    MLKEM768PublicKey,
)
from cryptography.hazmat.primitives.asymmetric.x25519 import (
    X25519PrivateKey,
    X25519PublicKey,
)

SSH_KEX = "mlkem768x25519-sha256"
HYBRID = "X25519MLKEM768"
KEMS = ("ML-KEM-768", HYBRID, SSH_KEX)


def _combine(algorithm: str, pq: bytes, classical: bytes) -> bytes:
    combined = pq + classical
    return sha256(combined).digest() if algorithm == SSH_KEX else combined


def respond(algorithm: str, offer: bytes) -> tuple[bytes, bytes]:
    """Return (reply, secret). The caller authenticates the transcript."""
    if algorithm not in KEMS or len(offer) != (
        1184 if algorithm == KEMS[0] else 1216
    ):
        raise ValueError("invalid KEM or public key length")
    pq, ciphertext = MLKEM768PublicKey.from_public_bytes(
        offer[:1184]
    ).encapsulate()
    if algorithm == KEMS[0]:
        return ciphertext, pq
    key = X25519PrivateKey.generate()
    classical = key.exchange(X25519PublicKey.from_public_bytes(offer[1184:]))
    return ciphertext + key.public_key().public_bytes_raw(), _combine(
        algorithm, pq, classical
    )


class Exchange:
    """Use a fresh client exchange for each offer."""

    def __init__(self, algorithm: str) -> None:
        if algorithm not in KEMS:
            raise ValueError("unsupported KEM")
        self._algorithm = algorithm
        self._pq = MLKEM768PrivateKey.generate()
        self._x = None if algorithm == KEMS[0] else X25519PrivateKey.generate()
        self._used = False

    def offer(self) -> bytes:
        public = self._pq.public_key().public_bytes_raw()
        return (
            public
            if self._x is None
            else public + self._x.public_key().public_bytes_raw()
        )

    def finish(self, reply: bytes) -> bytes:
        if self._used:
            raise ValueError("exchange already consumed")
        self._used = True
        if len(reply) != (1088 if self._x is None else 1120):
            raise ValueError("invalid KEM reply length")
        pq = self._pq.decapsulate(reply[:1088])
        if self._x is None:
            return pq
        classical = self._x.exchange(
            X25519PublicKey.from_public_bytes(reply[1088:])
        )
        return _combine(self._algorithm, pq, classical)
