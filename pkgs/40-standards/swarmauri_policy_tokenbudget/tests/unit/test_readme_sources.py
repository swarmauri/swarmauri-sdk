import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_policy_tokenbudget import TokenBudgetPolicy


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_policy_tokenbudget")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.guardrails", name="TokenBudgetPolicy"
    )
    assert entry.load() is TokenBudgetPolicy


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "True"), ("usage", "False")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    from tempfile import TemporaryDirectory
    from pathlib import Path
    from swarmauri_standard.records.guardrails import GuardrailContext

    with TemporaryDirectory() as temp:
        policy = TokenBudgetPolicy(ledger=Path(temp) / "budget.sqlite")
        from concurrent.futures import ThreadPoolExecutor

        ctx = GuardrailContext(
            "generate", metadata={"input_tokens": 600, "max_tokens": 400}
        )
        assert policy.evaluate(ctx) and not policy.ledger.exists()

        def claim(_):
            try:
                TokenBudgetPolicy(ledger=policy.ledger).claim(ctx)
                return 1
            except PermissionError:
                return 0

        with ThreadPoolExecutor(6) as pool:
            assert sum(pool.map(claim, range(12))) == 3
        assert not policy.evaluate(ctx)
        for n, m in [(True, 1), (1, 401), (0, 1), (601, 1)]:
            with pytest.raises(PermissionError):
                policy.claim(
                    GuardrailContext(
                        "generate",
                        metadata={"input_tokens": n, "max_tokens": m},
                    )
                )
