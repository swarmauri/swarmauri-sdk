import swarmauri_rust_tokenizer
import pytest


@pytest.mark.i9n
def test_native_tokenizer():
    tokenizer = swarmauri_rust_tokenizer.WhitespaceTokenizer()
    assert tokenizer.tokenize("hello world") == ["hello", "world"]


@pytest.mark.i9n
def test_native_normalization():
    assert swarmauri_rust_tokenizer.lowercase("Swarmauri") == "swarmauri"


@pytest.mark.i9n
def test_native_module_version():
    assert isinstance(swarmauri_rust_tokenizer.__version__, str)
    assert swarmauri_rust_tokenizer.__version__
