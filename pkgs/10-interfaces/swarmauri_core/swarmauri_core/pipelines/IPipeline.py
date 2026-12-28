from swarmauri_core.pipelines.vocabulary import IPipelineStatusValue
from abc import ABC, abstractmethod
from typing import Any, Callable


class IPipeline(ABC):
    """
    Interface defining core methods for pipeline execution and management.
    """

    @abstractmethod
    def add_task(self, task: Callable, *args: Any, **kwargs: Any) -> None:
        """
        Add a task to the pipeline.

        :param task: Callable task to be executed
        :param args: Positional arguments for the task
        :param kwargs: Keyword arguments for the task
        """

    @abstractmethod
    def execute(self, *args: Any, **kwargs: Any) -> list[Any]:
        """
        Execute the entire pipeline.

        :return: List of results from pipeline execution
        """

    @abstractmethod
    def get_status(self) -> IPipelineStatusValue:
        """
        Get the current status of the pipeline.

        :return: Current pipeline status
        """

    @abstractmethod
    def reset(self) -> None:
        """
        Reset the pipeline to its initial state.
        """
