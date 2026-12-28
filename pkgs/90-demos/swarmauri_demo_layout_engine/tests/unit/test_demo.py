import pytest
from importlib import import_module
from starlette.testclient import TestClient
from swarmauri_demo_layout_engine.demo import APPS


@pytest.mark.parametrize("scenario", APPS.values())
def test_app(scenario):
    module = import_module(f"swarmauri_demo_layout_engine.{scenario}.server")
    with TestClient(module.app) as client:
        page = client.get("/")
        assert page.status_code == 200
        assert "text/html" in page.headers["content-type"]
        manifest = client.get("/manifest.json")
        assert manifest.status_code == 200
        assert manifest.json()
