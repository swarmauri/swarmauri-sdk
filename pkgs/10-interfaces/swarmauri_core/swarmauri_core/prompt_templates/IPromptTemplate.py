from swarmauri_core.prompts.ITemplate import ITemplate
from abc import ABC, abstractmethod
from typing import Any, Union


class IPromptTemplate(ITemplate):
    """
    Interface for template-based prompt generation within the SwarmAURI
    framework.
    Defines standard operations and attributes for managing and utilizing
    templates.
    """

    @abstractmethod
    def __call__(self, **kwargs: dict[str, Any]) -> str:
        """
        Abstract method that subclasses must implement to define the behavior
        of the prompt template when called.

        """
