import pytest
from swarmauri_crypto_mlkem.exchange import Exchange, respond, SSH_KEX, HYBRID


@pytest.mark.unit
@pytest.mark.parametrize(
    "algorithm,pk,ct,size",
    [
        ("ML-KEM-768", 1184, 1088, 32),
        (HYBRID, 1216, 1120, 64),
        (SSH_KEX, 1216, 1120, 32),
    ],
)
def test_exchange(algorithm, pk, ct, size):
    client = Exchange(algorithm)
    offer = client.offer()
    reply, secret = respond(algorithm, offer)
    assert (len(offer), len(reply), len(secret)) == (pk, ct, size)
    assert client.finish(reply) == secret
    with pytest.raises(ValueError):
        client.finish(reply)
    with pytest.raises(ValueError):
        respond(algorithm, offer[:-1])
    with pytest.raises(ValueError):
        Exchange(algorithm).finish(reply + b"x")


@pytest.mark.unit
def test_ssh_combiner():
    from hashlib import sha256
    from cryptography.hazmat.primitives.asymmetric import mlkem, x25519

    pq = mlkem.MLKEM768PrivateKey.generate()
    x = x25519.X25519PrivateKey.generate()
    offer = (
        pq.public_key().public_bytes_raw() + x.public_key().public_bytes_raw()
    )
    reply, secret = respond(SSH_KEX, offer)
    assert (
        secret
        == sha256(
            pq.decapsulate(reply[:1088])
            + x.exchange(
                x25519.X25519PublicKey.from_public_bytes(reply[1088:])
            )
        ).digest()
    )
    with pytest.raises(ValueError):
        respond(SSH_KEX, offer[:-32] + bytes(32))
    with pytest.raises(ValueError):
        Exchange("unknown")
