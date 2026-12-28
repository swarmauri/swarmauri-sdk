import json
import subprocess
from typing import Dict, List, Literal
from uuid import uuid4

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tools.ToolBase import ToolBase

from swarmauri_parameter_default.Parameter import Parameter


_CONTAINER_IMAGE = "python:3.11-alpine"
_CONTAINER_TIMEOUT_SECONDS = 5
_WORKER_TIMEOUT_SECONDS = 3
_MAX_SOURCE_BYTES = 64 * 1024
_MAX_OUTPUT_BYTES = 64 * 1024
# The worker's ASCII JSON can expand each control byte to six characters.
_MAX_RESPONSE_BYTES = 6 * _MAX_OUTPUT_BYTES + len(
    json.dumps({"status": "error", "output": ""})
)

_ISOLATED_WORKER = r"""
import json
import subprocess
import sys

source_limit = int(sys.argv[1])
output_limit = int(sys.argv[2])
timeout = float(sys.argv[3])


def respond(status, output):
    sys.stdout.write(json.dumps({"status": status, "output": output}))


source = sys.stdin.read(source_limit + 1)
if len(source.encode("utf-8")) > source_limit:
    respond("error", "source exceeds the execution limit")
    raise SystemExit(0)

try:
    completed = subprocess.run(
        [sys.executable, "-I", "-S", "-"],
        input=source,
        capture_output=True,
        text=True,
        timeout=timeout,
        check=False,
        cwd="/tmp",
        env={
            "HOME": "/tmp",
            "PATH": "/usr/local/bin:/usr/bin:/bin",
            "PYTHONDONTWRITEBYTECODE": "1",
            "PYTHONUNBUFFERED": "1",
        },
    )
except subprocess.TimeoutExpired:
    respond("error", "execution timed out")
    raise SystemExit(0)

if completed.returncode == 0:
    output = completed.stdout
    status = "ok"
else:
    output = completed.stderr.strip() or (
        f"worker exited with status {completed.returncode}"
    )
    status = "error"

if len(output.encode("utf-8")) > output_limit:
    respond("error", "execution output exceeds the result limit")
else:
    respond(status, output)
"""


@ComponentBase.register_type(ToolBase, "CodeInterpreterTool")
class CodeInterpreterTool(ToolBase):
    version: str = "1.0.0"
    parameters: List[Parameter] = Field(
        default_factory=lambda: [
            Parameter(
                name="user_code",
                input_type="string",
                description=(
                    "Executes the provided Python code in an ephemeral, "
                    "network-disabled Docker container with resource limits "
                    "and returns its standard output."
                ),
                required=True,
            )
        ]
    )
    name: str = "CodeInterpreterTool"
    description: str = (
        "Executes Python code in a resource-limited, network-disabled "
        "container and captures its output."
    )
    type: Literal["CodeInterpreterTool"] = "CodeInterpreterTool"

    def __call__(self, user_code: str) -> Dict[str, str]:
        """
        Executes the provided user code and captures its stdout output.

        Parameters:
            user_code (str): Python code to be executed.

        Returns:
            Dict[str, str]: Captured output or an execution error message.
        """
        return {"code_output": self.execute_code(user_code)}

    def execute_code(self, user_code: str) -> str:
        """
        Execute user code in an isolated container and capture its output.

        Args:
            user_code (str): Python code to be executed.

        Returns:
            str: Captured output or error message from the executed code.
        """
        if len(user_code.encode("utf-8")) > _MAX_SOURCE_BYTES:
            return "An error occurred: source exceeds the execution limit"

        container_name = f"swarmauri-code-{uuid4().hex}"
        try:
            completed = subprocess.run(
                self._container_command(container_name),
                input=user_code,
                capture_output=True,
                encoding="utf-8",
                timeout=_CONTAINER_TIMEOUT_SECONDS,
                check=False,
                shell=False,
            )
        except subprocess.TimeoutExpired:
            self._remove_container(container_name)
            return "An error occurred: execution timed out"
        except UnicodeDecodeError:
            return "An error occurred: invalid worker response"
        except OSError:
            return "An error occurred: isolated runtime is unavailable"

        if completed.returncode != 0:
            return "An error occurred: isolated worker failed"
        if len(completed.stdout.encode("utf-8")) > _MAX_RESPONSE_BYTES:
            return "An error occurred: invalid worker response"

        try:
            response = json.loads(completed.stdout)
        except (json.JSONDecodeError, TypeError):
            return "An error occurred: invalid worker response"

        if (
            not isinstance(response, dict)
            or set(response) != {"status", "output"}
            or response.get("status") not in ("ok", "error")
            or not isinstance(response.get("output"), str)
        ):
            return "An error occurred: invalid worker response"

        try:
            output_bytes = len(response["output"].encode("utf-8"))
        except UnicodeEncodeError:
            return "An error occurred: invalid worker response"
        if output_bytes > _MAX_OUTPUT_BYTES:
            return (
                "An error occurred: execution output exceeds the result limit"
            )

        if response["status"] == "error":
            return f"An error occurred: {response['output']}"
        return response["output"]

    @staticmethod
    def _container_command(container_name: str) -> List[str]:
        """Build the fixed isolation boundary for one execution."""
        return [
            "docker",
            "run",
            "--rm",
            "--interactive",
            "--name",
            container_name,
            "--network=none",
            "--read-only",
            "--cap-drop=ALL",
            "--security-opt=no-new-privileges:true",
            "--pids-limit=32",
            "--memory=128m",
            "--memory-swap=128m",
            "--cpus=0.5",
            "--ipc=none",
            "--ulimit=nofile=32:32",
            "--ulimit=core=0:0",
            "--tmpfs=/tmp:rw,noexec,nosuid,nodev,size=16m,mode=1777",
            "--user=65534:65534",
            "--workdir=/tmp",
            "--env=HOME=/tmp",
            "--env=PYTHONDONTWRITEBYTECODE=1",
            "--env=PYTHONUNBUFFERED=1",
            "--",
            _CONTAINER_IMAGE,
            "python3",
            "-I",
            "-S",
            "-c",
            _ISOLATED_WORKER,
            str(_MAX_SOURCE_BYTES),
            str(_MAX_OUTPUT_BYTES),
            str(_WORKER_TIMEOUT_SECONDS),
        ]

    @staticmethod
    def _remove_container(container_name: str) -> None:
        """Force-remove a timed-out worker without exposing its output."""
        try:
            subprocess.run(
                ["docker", "rm", "--force", "--", container_name],
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=2,
                check=False,
                shell=False,
            )
        except (OSError, subprocess.TimeoutExpired):
            pass
