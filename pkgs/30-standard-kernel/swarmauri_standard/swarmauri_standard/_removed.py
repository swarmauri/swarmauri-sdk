"""Explain removed Standard imports without loading provider code."""

import warnings
from typing import NoReturn


def removed(
    name: str, replacement: str = "the standalone package"
) -> NoReturn:
    message = (
        f"{name} is deprecated and has been removed. "
        f"Install {replacement} listed in "
        "https://github.com/swarmauri/swarmauri-sdk/blob/master/"
        "docs/migrations/standard-components.md"
    )
    warnings.warn(message, DeprecationWarning, stacklevel=3)
    raise ModuleNotFoundError(message, name=name)
