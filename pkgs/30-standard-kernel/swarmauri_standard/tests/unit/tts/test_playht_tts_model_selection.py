import importlib
import sys
import warnings

import httpx
import pytest

pytestmark = pytest.mark.unit

MODULE = "swarmauri_standard.llms.PlayHTModel"


def _fresh_import():
    sys.modules.pop(MODULE, None)
    return importlib.import_module(MODULE)


def test_import_emits_deprecation_warning():
    sys.modules.pop(MODULE, None)
    with pytest.warns(DeprecationWarning, match=r"Play\.ht has discontinued"):
        importlib.import_module(MODULE)


def test_constructor_emits_deprecation_warning():
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", DeprecationWarning)
        module = _fresh_import()

    with (
        pytest.warns(DeprecationWarning, match=r"Play\.ht has discontinued"),
        pytest.raises(RuntimeError, match=r"Play\.ht has discontinued"),
    ):
        module.PlayHTModel()


@pytest.mark.parametrize(
    "credentials", [{}, {"api_key": "old-key", "user_id": "old-user"}]
)
def test_retired_provider_fails_before_network(monkeypatch, credentials):
    def forbidden(*args, **kwargs):
        pytest.fail("Retired provider attempted network access")

    monkeypatch.setattr(httpx, "Client", forbidden)
    monkeypatch.setattr(httpx, "AsyncClient", forbidden)

    with warnings.catch_warnings():
        warnings.simplefilter("ignore", DeprecationWarning)
        module = _fresh_import()

    with (
        pytest.warns(DeprecationWarning, match=r"Play\.ht has discontinued"),
        pytest.raises(RuntimeError, match=r"Play\.ht has discontinued"),
    ):
        module.PlayHTModel(**credentials)
