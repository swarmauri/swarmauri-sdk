from typing import Literal

from swarmauri_core.geo_stores import IGeoStore

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class GeoStoreBase(IGeoStore, ComponentBase):
    """Base component for geographic point stores."""

    resource: Literal["GeoStore"] = ResourceTypes.GEO_STORE.value
    type: Literal["GeoStoreBase"] = "GeoStoreBase"
