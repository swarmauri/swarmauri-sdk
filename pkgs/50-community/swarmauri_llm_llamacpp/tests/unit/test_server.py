import asyncio
from unittest.mock import AsyncMock, Mock
import pytest
from swarmauri_core.transports.i_http_client import IHttpClient
from swarmauri_llm_llamacpp import LlamaCppInferenceServer


@pytest.fixture
def config(tmp_path):
    model = tmp_path / "test.gguf"
    model.touch()
    return dict(
        model_path=model, model_alias="local", probe=Mock(spec=IHttpClient)
    )


def test_tls(config):
    with pytest.raises(ValueError, match="both TLS"):
        LlamaCppInferenceServer(**config, tls_key="key")
    s = LlamaCppInferenceServer(**config, tls_key="key", tls_cert="crt")
    assert s.endpoint == "https://127.0.0.1:8080"
    assert "probe" not in s.model_dump()
    assert "--ssl-key-file" in s._command()


@pytest.mark.asyncio
@pytest.mark.parametrize("status", [200, 503])
async def test_shutdown(config, monkeypatch, status):
    proc = Mock(returncode=None, pid=55, wait=AsyncMock())
    monkeypatch.setattr(
        asyncio, "create_subprocess_exec", AsyncMock(return_value=proc)
    )
    config["probe"].arequest = AsyncMock(return_value=Mock(status_code=status))
    server = LlamaCppInferenceServer(**config, startup_timeout=0.05)
    if status == 200:
        async with server:
            assert server.pid == 55
    else:
        with pytest.raises(TimeoutError):
            await server.start()
    await server.stop()
    proc.terminate.assert_called_once()
    assert server.pid is None
