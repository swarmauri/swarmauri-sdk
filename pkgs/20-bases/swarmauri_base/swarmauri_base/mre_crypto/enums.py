"""Mre crypto runtime enums."""

from enum import Enum


class MreMode(str, Enum):
    ENC_ONCE_HEADERS = "enc_once_headers"
    SEALED_PER_RECIPIENT = "sealed_per_recipient"
    SEALED_CEK_AEAD = "sealed_cek_aead"
