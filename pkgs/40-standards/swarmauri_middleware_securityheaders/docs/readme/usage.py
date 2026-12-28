from starlette.applications import Starlette
from starlette.responses import JSONResponse
from swarmauri_middleware_securityheaders import SecurityHeadersMiddleware

app = Starlette()
app.add_middleware(SecurityHeadersMiddleware)


async def read_root(_request):
    return JSONResponse({"status": "ok"})


app.add_route("/", read_root)
