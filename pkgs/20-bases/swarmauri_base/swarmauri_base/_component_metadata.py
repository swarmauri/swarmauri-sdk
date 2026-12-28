"""Shared component metadata without logger construction or discovery."""

from pydantic import ConfigDict

from swarmauri_base.DynamicBase import DynamicBase
from swarmauri_base.ServiceMixin import ServiceMixin
from swarmauri_base.TomlMixin import TomlMixin
from swarmauri_base.YamlMixin import YamlMixin


class _ComponentMetadata(YamlMixin, TomlMixin, ServiceMixin, DynamicBase):
    """Share wire fields across independently registered public roots."""

    name: str | None = None
    version: str = "0.1.0"

    model_config = ConfigDict(arbitrary_types_allowed=True)
