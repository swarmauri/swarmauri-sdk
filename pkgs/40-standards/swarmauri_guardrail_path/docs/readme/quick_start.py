from pathlib import Path

from swarmauri_standard.records.guardrails import GuardrailContext
from swarmauri_guardrail_path import PathGuardrail

root = Path(__file__).resolve().parent

policy = PathGuardrail(allowed_roots=[root])

context = GuardrailContext("tool.execute", input={"path": root / "report.txt"})
assert policy.evaluate(context).allowed
