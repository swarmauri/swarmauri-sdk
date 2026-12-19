import pytest
from swarmauri_base.search_strategies import SearchStrategyBase
from swarmauri_core.search_strategies import ISearchStrategy


@pytest.mark.unit
def test_resource():
    assert issubclass(SearchStrategyBase, ISearchStrategy)
    assert (
        SearchStrategyBase.model_fields["resource"].default == "SearchStrategy"
    )
