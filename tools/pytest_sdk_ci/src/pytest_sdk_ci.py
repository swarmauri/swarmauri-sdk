"""Repository-local pytest plugin for SDK package validation."""

from pathlib import Path

import pytest


@pytest.fixture
def native_wheel_path():
    """A compiled wheel in the Git cache layout used by the pinned uv."""
    return Path("sdists-v10/git/source/commit/gensim-4-cp314.whl")
