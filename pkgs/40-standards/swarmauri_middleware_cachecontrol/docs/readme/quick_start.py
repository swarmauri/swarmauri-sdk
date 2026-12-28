from starlette.applications import Starlette
from starlette.responses import JSONResponse
from starlette.testclient import TestClient

from swarmauri_middleware_cachecontrol import CacheControlMiddleware

app = Starlette()
app.add_middleware(
    lambda downstream: CacheControlMiddleware(max_age=60, app=downstream)
)


async def status(_request):
    return JSONResponse({"state": "fresh"})


app.add_route("/status", status)


def main() -> None:
    client = TestClient(app)
    response = client.get("/status")
    response.raise_for_status()

    print("Cache-Control:", response.headers["Cache-Control"])
    print("ETag:", response.headers["ETag"])
    print("Vary:", response.headers["Vary"])
    print("Payload:", response.json())


if __name__ == "__main__":
    main()
