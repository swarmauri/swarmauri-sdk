import pytest
from swarmauri_middleware_stdio import StdioMiddleware


Starlette = pytest.importorskip("starlette.applications").Starlette
BaseHTTPMiddleware = pytest.importorskip(
    "starlette.middleware.base"
).BaseHTTPMiddleware
JSONResponse = pytest.importorskip("starlette.responses").JSONResponse
TestClient = pytest.importorskip("starlette.testclient").TestClient


@pytest.mark.i9n
def test_starlette_integration() -> None:
    app = Starlette()
    app.add_middleware(BaseHTTPMiddleware, dispatch=StdioMiddleware().dispatch)

    async def ping(_request):
        return JSONResponse({"pong": True})

    app.add_route("/ping", ping)
    client = TestClient(app)
    response = client.get("/ping")
    assert response.json() == {"pong": True}
