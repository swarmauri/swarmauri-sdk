"""Domain vocabularies and exceptions are owned by implementation packages."""

from enum import Enum
from importlib import import_module
from importlib.util import find_spec
from inspect import isclass
from pathlib import Path

import pytest
import swarmauri_core

pytestmark = pytest.mark.unit


def test_no_runtime_enums_or_errors_in_core():
    root = Path(swarmauri_core.__file__).parent
    violations = []
    for path in root.rglob("*.py"):
        relative = path.relative_to(root.parent).with_suffix("")
        name = ".".join(relative.parts).removesuffix(".__init__")
        module = import_module(name)
        for key, value in vars(module).items():
            if isclass(value) and issubclass(value, (Enum, BaseException)):
                violations.append(f"{name}.{key}")
        for key in getattr(module, "__all__", ()):
            assert hasattr(module, key), f"{name}.{key}"
    assert not violations, violations


@pytest.mark.parametrize(
    "module",
    [
        "key_providers.types",
        "run_stores.errors",
        "tasks.models",
        "delegation.models",
        "transports.enums",
        "transports.http_errors",
    ],
)
def test_runtime_only_modules_are_retired(module):
    assert find_spec("swarmauri_core." + module) is None
