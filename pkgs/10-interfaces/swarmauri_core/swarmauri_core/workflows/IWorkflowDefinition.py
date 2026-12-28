"""IWorkflowDefinition contract."""

from abc import ABC, abstractmethod

from .IGraphDefinition import IGraphDefinition


class IWorkflowDefinition(ABC):
    """Define the interchangeable WorkflowDefinition contract."""

    @abstractmethod
    def definition(self) -> IGraphDefinition: ...
