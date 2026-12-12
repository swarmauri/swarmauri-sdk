"""Regression coverage for the SDK Python support policy."""

import importlib.util
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location(
    "verify_python_support", Path(__file__).parents[1] / "verify_python_support.py"
)
policy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(policy)


@pytest.fixture
def project():
    return {
        "requires-python": ">=3.11,<3.16",
        "classifiers": [
            f"Programming Language :: Python :: 3.{minor}" for minor in range(11, 16)
        ],
    }


def test_supported_range(project):
    assert not policy.check_project(project)


@pytest.mark.parametrize(
    "declaration",
    [">=3.10,<3.16", ">=3.11,<3.15", ">=3.11", ">=3.11,!=3.13.*,<3.16", ""],
)
def test_rejects_other_ranges(project, declaration):
    project["requires-python"] = declaration
    assert policy.check_project(project)


def test_classifiers_match_supported_minors(project):
    project["classifiers"].pop()
    project["classifiers"].append("Programming Language :: Python :: 3.10")
    assert policy.check_project(project) == [
        "missing Python 3.15 classifier",
        "unexpected Python 3.10 classifier",
    ]
