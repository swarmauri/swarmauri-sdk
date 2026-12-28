from inspect import isabstract

import pytest
from swarmauri_core.storage import IImageStorage, IStorageAdapter


@pytest.mark.unit
def test_image_storage_contract():
    assert isabstract(IImageStorage)
    assert IImageStorage.__abstractmethods__ == {"upload"}
    assert not issubclass(IImageStorage, IStorageAdapter)
