"""Executable version of the README usage example."""

from collections.abc import Awaitable, Callable

import pytest

from swarmauri_middleware_ratelimit import RateLimitMiddleware


Starlette = pytest.importorskip("starlette.applications").Starlette
BaseHTTPMiddleware = pytest.importorskip(
    "starlette.middleware.base"
).BaseHTTPMiddleware
JSONResponse = pytest.importorskip("starlette.responses").JSONResponse
Request = pytest.importorskip("starlette.requests").Request
TestClient = pytest.importorskip("starlette.testclient").TestClient
Response = pytest.importorskip("starlette.responses").Response


@pytest.mark.example
def test_readme_rate_limit_example() -> None:
    """Verify the README example matches the actual middleware behavior."""

    app = Starlette()
    rate_limiter = RateLimitMiddleware(rate_limit=2, time_window=60)

    async def limit_requests(
        request: Request, call_next: Callable[[Request], Awaitable[Response]]
    ) -> Response:
        return await rate_limiter.dispatch(request, call_next)

    app.add_middleware(BaseHTTPMiddleware, dispatch=limit_requests)

    async def ping(_request):
        return JSONResponse({"status": "ok"})

    app.add_route("/ping", ping)
    client = TestClient(app)

    assert client.get("/ping").status_code == 200
    assert client.get("/ping").status_code == 200

    response = client.get("/ping")
    assert response.status_code == 429
    assert response.text == "Rate limit exceeded"
