from starlette.applications import Starlette
from starlette.responses import JSONResponse

from swarmauri_middleware_llamaguard import LlamaGuardMiddleware

app = Starlette()
app.add_middleware(lambda downstream: LlamaGuardMiddleware(app=downstream))


async def health_check(_request):
    return JSONResponse({"status": "ok"})


app.add_route("/health", health_check)
