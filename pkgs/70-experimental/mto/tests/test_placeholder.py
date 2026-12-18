from importlib.metadata import version

import pytest

import mto


@pytest.mark.unit
def test_mto_placeholder_metadata():
    assert mto.__version__ == version("mto")
    assert mto.PLANNING_STAGE is True
    assert mto.INTENDED_SCOPE == "monotone operators"
