"""Measure raw KEM operations without TLS or envelopes."""

from statistics import median
from timeit import repeat
from swarmauri_crypto_mlkem.parameters import (
    available,
    key_pair,
    encapsulate,
    decapsulate,
)


def measure(alg):
    public, seed = key_pair(alg)
    secret, ct = encapsulate(alg.value, public)
    assert decapsulate(alg.value, seed, ct) == secret
    operations = {
        "keygen": lambda: key_pair(alg),
        "encaps": lambda: encapsulate(alg.value, public),
        "decaps": lambda: decapsulate(alg.value, seed, ct),
    }
    return {
        op: round(median(repeat(fn, number=100, repeat=5)) * 10000, 2)
        for op, fn in operations.items()
    }


if __name__ == "__main__":
    for parameter in available():
        print(parameter.value, "microseconds", measure(parameter))
