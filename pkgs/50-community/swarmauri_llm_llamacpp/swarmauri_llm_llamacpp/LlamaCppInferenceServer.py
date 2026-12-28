"""Run llama-server with a caller-owned HTTP health probe."""

import asyncio
import subprocess
from pathlib import Path
from typing import Literal, Self

from pydantic import Field, PrivateAttr, model_validator
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.inference_servers import InferenceServerBase
from swarmauri_core.transports.http_errors import HttpRequestError
from swarmauri_core.transports.i_http_client import IHttpClient


@ComponentBase.register_type(InferenceServerBase, "LlamaCppInferenceServer")
class LlamaCppInferenceServer(InferenceServerBase):
    """Start one GGUF model. The caller owns the probe and credential files."""

    type: Literal["LlamaCppInferenceServer"] = "LlamaCppInferenceServer"
    executable: str = "llama-server"
    model_path: Path
    model_alias: str = Field(min_length=1)
    host: str = "127.0.0.1"
    port: int = Field(default=8080, ge=1, le=65535)
    context_size: int = Field(default=4096, gt=0)
    gpu_layers: int = Field(default=0, ge=0)
    tls_key: Path | None = None
    tls_cert: Path | None = None
    api_key_file: Path | None = None
    log_path: Path | None = None
    startup_timeout: float = Field(default=90, gt=0)
    probe: IHttpClient = Field(exclude=True, repr=False)
    _process: asyncio.subprocess.Process | None = PrivateAttr(default=None)

    @model_validator(mode="after")
    def _check_tls(self) -> Self:
        if (self.tls_key is None) != (self.tls_cert is None):
            raise ValueError("Supply both TLS key and certificate")
        return self

    @property
    def endpoint(self) -> str:
        scheme = "https" if self.tls_cert else "http"
        host = f"[{self.host}]" if ":" in self.host else self.host
        return f"{scheme}://{host}:{self.port}"

    @property
    def pid(self) -> int | None:
        return self._process.pid if self._process else None

    def _command(self) -> list[str]:
        args = [
            self.executable,
            "-m",
            str(self.model_path),
            "--host",
            self.host,
            "--port",
            str(self.port),
            "-c",
            str(self.context_size),
            "-np",
            "1",
            "-ngl",
            str(self.gpu_layers),
            "--jinja",
            "--reasoning",
            "off",
            "--no-webui",
            "--alias",
            self.model_alias,
        ]
        for flag, path in [
            ("--ssl-key-file", self.tls_key),
            ("--ssl-cert-file", self.tls_cert),
            ("--api-key-file", self.api_key_file),
        ]:
            if path:
                args.extend([flag, str(path)])
        return args

    async def start(self) -> None:
        if self._process is not None:
            raise RuntimeError("Server already started")
        if not self.model_path.is_file():
            raise FileNotFoundError(self.model_path)
        log = self.log_path.open("ab") if self.log_path else None
        try:
            self._process = await asyncio.create_subprocess_exec(
                *self._command(),
                stdout=log if log else asyncio.subprocess.DEVNULL,
                stderr=asyncio.subprocess.STDOUT,
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
            )
        finally:
            if log:
                log.close()
        try:
            async with asyncio.timeout(self.startup_timeout):
                while self._process.returncode is None:
                    try:
                        response = await self.probe.arequest("GET", "/health")
                        if (
                            response.status_code == 200
                            and self._process.returncode is None
                        ):
                            return
                    except HttpRequestError:
                        pass
                    await asyncio.sleep(0.25)
                raise RuntimeError(
                    f"llama-server exited with code {self._process.returncode}"
                )
        except BaseException:
            await self.stop()
            raise

    async def stop(self) -> None:
        process = self._process
        if process is None:
            return
        if process.returncode is None:
            try:
                process.terminate()
                await asyncio.wait_for(process.wait(), timeout=15)
            except TimeoutError:
                process.kill()
            except ProcessLookupError:
                pass
        await process.wait()
        self._process = None
