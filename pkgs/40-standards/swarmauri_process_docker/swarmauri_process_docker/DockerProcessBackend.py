from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.processes import ContainerProcessBackendBase
from swarmauri_base.processes import ProcessRequest
from swarmauri_process_subprocess import SubprocessBackend


@ComponentBase.register_type(
    ContainerProcessBackendBase, "DockerProcessBackend"
)
class DockerProcessBackend(ContainerProcessBackendBase):
    """Run and control processes in a docker workspace."""

    type: Literal["DockerProcessBackend"] = "DockerProcessBackend"

    def __init__(self, *, transport=None):
        super().__init__(
            transport if transport is not None else SubprocessBackend(),
            request_factory=ProcessRequest,
        )

    def _exec(self, workspace, argv, interactive=False):
        flags = ("-i",) if interactive else ()
        return ("docker", "exec", *flags, "--", workspace, *argv)

    def open_workspace(self, name: str, image: str) -> str:
        return self._control(
            (
                "docker",
                "run",
                "-d",
                "--name",
                name,
                "--",
                image,
                "sleep",
                "infinity",
            )
        )

    def close_workspace(self, name: str) -> None:
        self._control(("docker", "rm", "-f", "--", name))
