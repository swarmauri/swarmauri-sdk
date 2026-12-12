import pytest

from swarmauri_base.secrets import resolve_secret_ref


@pytest.mark.unit
def test_environment_secret(monkeypatch):
    monkeypatch.setenv("TEST_SECRET", "example")
    assert resolve_secret_ref("env:TEST_SECRET") == "example"
    assert resolve_secret_ref(":TEST_SECRET") == "example"
    monkeypatch.delenv("TEST_SECRET")
    with pytest.raises(KeyError):
        resolve_secret_ref("env:TEST_SECRET")


@pytest.mark.unit
def test_explicit_secret_provider():
    with pytest.raises(RuntimeError):
        resolve_secret_ref("custom:key")
    assert (
        resolve_secret_ref("custom:key:part", providers={"custom": str.upper})
        == "KEY:PART"
    )


@pytest.mark.unit
@pytest.mark.parametrize("reference", ["", "env:", "missing-separator"])
def test_invalid_secret_reference(reference):
    with pytest.raises(ValueError):
        resolve_secret_ref(reference)
