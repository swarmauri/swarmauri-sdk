import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_policy_negativeknowledge import NegativeKnowledgePolicy


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_policy_negativeknowledge")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.guardrails", name="NegativeKnowledgePolicy"
    )
    assert entry.load() is NegativeKnowledgePolicy


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "False"), ("usage", "True")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    from swarmauri_standard.records.guardrails import GuardrailContext

    policy = NegativeKnowledgePolicy(scope="v1", rejected=frozenset({"bad"}))
    assert not policy.evaluate(GuardrailContext("propose", "bad"))
    assert policy.evaluate(
        GuardrailContext("propose", "ok", metadata={"scope": "v1"})
    )
