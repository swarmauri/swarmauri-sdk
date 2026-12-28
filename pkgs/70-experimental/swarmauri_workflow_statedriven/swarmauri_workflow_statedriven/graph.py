"""Workflow execution and offline Graphviz export."""

import json
import shutil
import struct
import subprocess
import tempfile
import warnings
from pathlib import Path
from typing import Any, Dict, Optional

from swarmauri_workflow_statedriven.base import WorkflowBase


def _quote(value: str) -> str:
    """Keep names inside a quoted DOT string, including quotes and slashes."""
    return json.dumps(value, ensure_ascii=False)


class WorkflowGraph(WorkflowBase):
    """An executable workflow with DOT and native Graphviz PNG export."""

    def execute(self, start: str, initial_input: Any) -> Dict[str, Any]:
        """
        File: workflows/graph.py
        Class: WorkflowGraph
        Method: execute

        Run the workflow from the given start state.
        """
        return self.run(start, initial_input)

    def to_dot(self) -> str:
        """
        File: workflows/graph.py
        Class: WorkflowGraph
        Method: to_dot

        Emit the workflow as a GraphViz DOT string.
        """
        lines = ["digraph workflow {"]
        for name in self.nodes:
            lines.append(f"  {_quote(name)};")
        for t in self.transitions:
            label = _quote(type(t.condition).__name__)
            lines.append(
                f"  {_quote(t.source)} -> {_quote(t.target)} [label={label}];"
            )
        lines.append("}")
        return "\n".join(lines)

    def visualize(self, filename: Optional[str] = None) -> str:
        """
        File: workflows/graph.py
        Class: WorkflowGraph
        Method: visualize

        Return the DOT source for the workflow. If `filename` is provided,
        write the DOT to `<filename>.dot`.

        Args:
            filename: Optional basename (no extension) for writing out a .dot
            file.

        Returns:
            The DOT source as a string.
        """
        dot_source = self.to_dot()
        if filename:
            dot_path = Path(f"{filename}.dot")
            dot_path.parent.mkdir(parents=True, exist_ok=True)
            dot_path.write_text(dot_source, encoding="utf-8")
        return dot_source

    def visualize_png_headless(
        self,
        output_path: str,
        width: int = 800,
        height: int = 600,
        vizjs_cdn: str | None = None,
        wasm_cdn: str | None = None,
    ) -> str:
        """Render locally using Graphviz dot and return the output path.

        Width and height bound the PNG in pixels (1 through 4096 each).
        The two legacy CDN arguments are ignored. No URLs are fetched.
        Rendering errors leave an existing destination unchanged.
        """
        if vizjs_cdn is not None or wasm_cdn is not None:
            warnings.warn(
                "CDN arguments are deprecated and ignored by Graphviz.",
                DeprecationWarning,
                stacklevel=2,
            )
        for dimension in (width, height):
            if type(dimension) is not int or not 1 <= dimension <= 4096:
                raise ValueError("PNG dimensions must be integers in 1..4096")

        dot = shutil.which("dot")
        if dot is None:
            raise RuntimeError(
                "Install Graphviz and put dot on PATH for PNG export."
            )

        # Graphviz measures size in inches. At 72 dpi one point is one pixel.
        command = [
            dot,
            "-Tpng",
            "-Gdpi=72",
            f"-Gsize={width / 72},{height / 72}",
        ]
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=path.parent) as directory:
            png = Path(directory) / "graph.png"
            with png.open("w+b") as output:
                try:
                    subprocess.run(
                        command,
                        input=self.to_dot().encode("utf-8"),
                        stdout=output,
                        stderr=subprocess.DEVNULL,
                        check=True,
                        timeout=15,
                    )
                except subprocess.TimeoutExpired:
                    raise RuntimeError(
                        "Graphviz timed out after 15 seconds."
                    ) from None
                except (OSError, subprocess.CalledProcessError):
                    raise RuntimeError(
                        "Graphviz failed to render PNG."
                    ) from None
                output.seek(0)
                header = output.read(24)
                if len(header) != 24 or not header.startswith(
                    b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"
                ):
                    raise RuntimeError("Graphviz returned invalid PNG output.")
                w, h = struct.unpack(">II", header[16:])
                output.seek(-12, 2)
                if not (
                    0 < w <= width
                    and 0 < h <= height
                    and output.read() == b"\x00\x00\x00\x00IEND\xaeB\x60\x82"
                ):
                    raise RuntimeError("Graphviz returned invalid PNG output.")
            png.replace(path)
        return str(path)
