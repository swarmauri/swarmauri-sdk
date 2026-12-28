import inspect
from swarmauri_base.tools.ToolExecutorBase import ToolExecutorBase
from swarmauri_core.tools.IToolExecutor import IToolExecutor


def test_abstract_executor_does_not_allocate_workers():
    assert inspect.isabstract(ToolExecutorBase)
    assert (
        ToolExecutorBase.__abstractmethods__
        == IToolExecutor.__abstractmethods__
    )
    assert (
        not {"_thread_pool", "_running", "_running_lock"}
        & ToolExecutorBase.__private_attributes__.keys()
    )
