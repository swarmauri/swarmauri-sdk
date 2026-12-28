from pydantic import Field, PrivateAttr
from swarmauri_values.pipelines import PipelineStatus
from typing import Any, Callable

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.pipelines.PipelineBase import PipelineBase


@ComponentBase.register_type(PipelineBase, "Pipeline")
class Pipeline(PipelineBase):
    """
    Concrete implementation of a pipeline with additional
    customization options.
    """

    type: str = "Pipeline"

    # Pydantic model fields
    tasks: list[dict[str, Any]] = Field(default_factory=list)
    parallel: bool = Field(default=False)
    _results: list[Any] = PrivateAttr(default_factory=list)
    _status: PipelineStatus = PipelineStatus.PENDING
    _error_handler: Callable[[Exception], Any] | None = None

    def add_task(self, task: Callable, *args: Any, **kwargs: Any) -> None:
        """
        Add a task to the pipeline.

        :param task: Callable task to be executed
        :param args: Positional arguments for the task
        :param kwargs: Keyword arguments for the task
        """
        task_entry = {"callable": task, "args": args, "kwargs": kwargs}
        self.tasks.append(task_entry)

    def execute(self, *args: Any, **kwargs: Any) -> list[Any]:
        """
        Execute pipeline tasks.

        :return: List of results from pipeline execution
        """
        try:
            self._status = PipelineStatus.RUNNING
            self._results = []

            if self.parallel:
                # Implement parallel execution logic
                from concurrent.futures import ThreadPoolExecutor

                with ThreadPoolExecutor() as executor:
                    futures = [
                        executor.submit(
                            task["callable"], *task["args"], **task["kwargs"]
                        )
                        for task in self.tasks
                    ]
                    self._results = [future.result() for future in futures]
            else:
                # Sequential execution
                for task in self.tasks:
                    result = task["callable"](*task["args"], **task["kwargs"])
                    self._results.append(result)

            self._status = PipelineStatus.COMPLETED
            return self._results

        except Exception as e:
            self._status = PipelineStatus.FAILED
            error = RuntimeError(f"Pipeline execution failed: {e}")
            if self._error_handler:
                return [self._error_handler(error)]
            raise error from e

    def get_status(self) -> PipelineStatus:
        """
        Get the current status of the pipeline.

        :return: Current pipeline status
        """
        return self._status

    def reset(self) -> None:
        """
        Reset the pipeline to its initial state.
        """
        self._results = []
        self._status = PipelineStatus.PENDING

    def get_results(self) -> list[Any]:
        """
        Get the results of the pipeline execution.

        :return: List of results
        """
        return self._results

    def with_error_handler(
        self, handler: Callable[[Exception], Any]
    ) -> "Pipeline":
        """
        Add a custom error handler to the pipeline.

        :param handler: Error handling function
        :return: Current pipeline instance
        """
        self._error_handler = handler
        return self
