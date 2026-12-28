"""Provider-neutral model interfaces."""

from .IBoundedGeneration import IBoundedGeneration
from .IModel import IModel
from .IModelCapabilities import IModelCapabilities

__all__ = ["IBoundedGeneration", "IModel", "IModelCapabilities"]
