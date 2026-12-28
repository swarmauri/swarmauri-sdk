from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.benchmarks.BenchmarkReportBase import BenchmarkReportBase


@ComponentBase.register_type(BenchmarkReportBase, "BenchmarkReport")
class BenchmarkReport(BenchmarkReportBase):
    """Default BenchmarkReport implementation."""

    type: Literal["BenchmarkReport"] = "BenchmarkReport"
