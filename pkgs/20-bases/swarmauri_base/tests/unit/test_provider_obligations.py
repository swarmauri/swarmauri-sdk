"""Provider hook, legacy keyword and polymorphic configuration regressions."""

import inspect
from typing import Literal
from unittest.mock import MagicMock

import pytest

from swarmauri_core.programs.IProgram import IProgram
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.EvaluatorBase import EvaluatorBase
from swarmauri_base.inner_products.InnerProductBase import InnerProductBase
from swarmauri_base.seminorms.SeminormBase import SeminormBase
from swarmauri_base.processes.ContainerProcessBackendBase import (
    ContainerProcessBackendBase,
)
from swarmauri_base.state.StateBase import StateBase
from swarmauri_base.model_providers.ModelCatalogBase import ModelCatalogBase
from swarmauri_base.model_providers.ModelProviderBase import ModelProviderBase
from swarmauri_base.model_providers.ProviderEndpointBase import (
    ProviderEndpointBase,
)
from swarmauri_base.model_providers.ProviderErrorMapperBase import (
    ProviderErrorMapperBase,
)
from swarmauri_base.model_providers.ProviderAuthBase import ProviderAuthBase

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "base,hook",
    [
        (EvaluatorBase, "_compute_score"),
        (InnerProductBase, "compute"),
        (SeminormBase, "compute"),
        (ContainerProcessBackendBase, "_exec"),
        (StateBase, "deep_copy"),
    ],
)
def test_provider_must_supply_hook(base, hook):
    assert inspect.isabstract(base)
    assert hook in base.__abstractmethods__


def test_evaluator_call_styles():
    class Constant(EvaluatorBase):
        def _compute_score(self, program, **kwargs):
            return 1.0, {}

    evaluator = Constant()
    item = MagicMock(spec=IProgram)
    assert (
        evaluator.evaluate(subject=item)[0]
        == evaluator.evaluate(program=item)[0]
    )
    with pytest.raises(TypeError):
        evaluator.evaluate(item, program=item)


def test_provider_round_trip_with_registered_catalog():
    @ComponentBase.register_type(ModelCatalogBase, "AuditCatalog")
    class AuditCatalog(ModelCatalogBase):
        type: Literal["AuditCatalog"] = "AuditCatalog"
        region_code: str

    provider = ModelProviderBase(
        catalog=AuditCatalog(region_code="west"),
        auth=ProviderAuthBase(),
        endpoints=ProviderEndpointBase(),
        error_mapper=ProviderErrorMapperBase(),
        api_key="never-emit",
    )
    payload = provider.model_dump(mode="json")
    assert "auth" not in payload and "api_key" not in payload
    restored = ModelProviderBase.model_validate(
        {**payload, "auth": provider.auth}
    )
    assert isinstance(restored.catalog, AuditCatalog)
    assert restored.catalog.region_code == "west"
