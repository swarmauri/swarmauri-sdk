"""Adapter for the binary TrustMark Q profile."""

from functools import lru_cache
from PIL import Image

_PREFIX = "1010110011010"


@lru_cache(maxsize=1)
def _model():
    from trustmark import TrustMark

    model = TrustMark(
        model_type="Q",
        device="cpu",
        encoding_type=TrustMark.Encoding.BCH_5,
        verbose=False,
        loadRemover=False,
    )
    if model.encoder is None or model.decoder is None:
        raise RuntimeError("TrustMark Q model files unavailable")
    return model


class TrustMarkReference:
    """Benchmark-only adapter, with no SDK entry point."""

    type = "TrustMarkReference"

    def detect(self, image):
        return self.extract(image) is not None

    def embed(self, image: Image.Image, payload: bytes) -> Image.Image:
        if len(payload) != 6:
            raise ValueError("Expected six bytes")
        if image.mode != "RGB":
            raise ValueError("Supply an RGB image")
        bits = _PREFIX + format(int.from_bytes(payload, "big"), "048b")
        return _model().encode(image.copy(), bits, MODE="binary")

    def extract(self, image: Image.Image) -> bytes | None:
        bits, found, version = _model().decode(
            image.convert("RGB"), MODE="binary"
        )
        if (
            not found
            or version != 1
            or len(bits) != 61
            or not bits.startswith(_PREFIX)
        ):
            return None
        return int(bits[len(_PREFIX) :], 2).to_bytes(6, "big")
