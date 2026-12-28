"""Signature contracts and scalar types."""

from .ISignature import ISignature as ISignature

KeyId = str
KeyVersion = int
Alg = str


__all__ = ["ISignature", "KeyId", "KeyVersion", "Alg"]
