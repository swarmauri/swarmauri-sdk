"""Validate service details obtained through IServiceRegistry."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.workflows import ServiceBindingBase


@ComponentBase.register_type(ServiceBindingBase, "ServiceBinding")
class ServiceBinding(ServiceBindingBase):
    """Validate service details obtained through IServiceRegistry."""

    type: Literal["ServiceBinding"] = "ServiceBinding"
