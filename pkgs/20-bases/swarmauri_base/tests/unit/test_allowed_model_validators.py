from pydantic import Field
from swarmauri_modelcapabilities_default import ModelCapabilities
import subprocess
import sys

import pytest
from pydantic import ValidationError

from swarmauri_base.image_gens.ImageGenBase import ImageGenBase
from swarmauri_base.stt.STTBase import STTBase

pytestmark = pytest.mark.unit


class LocalImageGen(ImageGenBase):
    capabilities: ModelCapabilities = Field(default_factory=ModelCapabilities)
    allowed_models: list[str] = ["img-small", "img-large/*"]

    def generate_image(self, *args, **kwargs):
        return None

    async def agenerate_image(self, *args, **kwargs):
        return None

    def batch_generate(self, *args, **kwargs):
        return None

    async def abatch_generate(self, *args, **kwargs):
        return None


class LocalSTT(STTBase):
    capabilities: ModelCapabilities = Field(default_factory=ModelCapabilities)
    allowed_models: list[str] = ["stt-small", "stt-large/*"]

    def predict(self, *args, **kwargs):
        return None

    async def apredict(self, *args, **kwargs):
        return None

    def stream(self, *args, **kwargs):
        return None

    async def astream(self, *args, **kwargs):
        return None

    def batch(self, *args, **kwargs):
        return None

    async def abatch(self, *args, **kwargs):
        return None


@pytest.mark.parametrize("cls", [LocalImageGen, LocalSTT])
@pytest.mark.parametrize("suffix", ["-small", "-large/v2"])
def test_allowed_model_name_is_accepted(cls, suffix):
    prefix = "img" if cls is LocalImageGen else "stt"
    model = cls(name=prefix + suffix)
    assert model.name == prefix + suffix


@pytest.mark.parametrize("cls", [LocalImageGen, LocalSTT])
def test_empty_model_name_is_accepted(cls):
    assert cls().name == ""


@pytest.mark.parametrize("cls", [LocalImageGen, LocalSTT])
def test_disallowed_model_name_keeps_its_message(cls):
    allowed = cls.model_fields["allowed_models"].default
    with pytest.raises(ValidationError) as excinfo:
        cls(name="not-a-model")
    assert (
        f"Model name not-a-model is not allowed. Choose from {allowed}"
        in str(excinfo.value)
    )


def test_bases_load_without_after_validator_deprecation():
    code = (
        "import warnings\n"
        "with warnings.catch_warnings(record=True) as caught:\n"
        "    warnings.simplefilter('always')\n"
        "    import swarmauri_base.image_gens.ImageGenBase\n"
        "    import swarmauri_base.stt.STTBase\n"
        "print(sum(\"mode='after' on a classmethod\" in str(w.message)"
        " and ('ImageGenBase' in w.filename or 'STTBase' in w.filename)"
        " for w in caught))\n"
    )
    result = subprocess.run(
        [sys.executable, "-c", code],
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stdout.strip() == "0"
