"""Guard the structured evaluation dependency and inheritance boundaries."""

import ast
from typing import Generic
from pydantic import BaseModel
from pathlib import Path

import pytest

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators import (
    CheckBase,
    CompositeEvaluatorBase,
    StructuredEvaluatorBase,
)
from swarmauri_core.evaluators import ICheck, ICompositeEvaluator, IEvaluator


@pytest.mark.unit
@pytest.mark.parametrize(
    "base,interface,parent",
    [
        (StructuredEvaluatorBase, IEvaluator, ComponentBase),
        (CheckBase, ICheck, StructuredEvaluatorBase),
        (CompositeEvaluatorBase, ICompositeEvaluator, StructuredEvaluatorBase),
    ],
)
def test_evaluator_contract_first(base, interface, parent):
    assert base.__bases__[0] is interface
    assert issubclass(base.__bases__[1], parent)
    assert base.__mro__.index(BaseModel) < base.__mro__.index(Generic)
    assert base.__mro__.index(interface) < base.__mro__.index(ComponentBase)


@pytest.mark.unit
def test_base_evaluation_code_does_not_import_default_records():
    root = Path(__file__).parents[2] / "swarmauri_base"
    for family in ("evaluator_results", "evaluators", "evaluator_pools"):
        for path in (root / family).rglob("*.py"):
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
                if isinstance(node, ast.ImportFrom):
                    imports = [node.module or ""]
                elif isinstance(node, ast.Import):
                    imports = [item.name for item in node.names]
                else:
                    continue
                for name in imports:
                    assert name.split(".")[0] != (
                        "swarmauri_evaluationrecords_default"
                    ), path
