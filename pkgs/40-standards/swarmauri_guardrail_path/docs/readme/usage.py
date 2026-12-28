from pathlib import Path

from swarmauri_guardrailrecords_default import GuardrailContext
from swarmauri_guardrail_path import PathGuardrail

root = Path(__file__).resolve().parent

policy = PathGuardrail(allowed_roots=[root])

context = GuardrailContext("tool.execute", input=root.parent / "other.txt")
assert not policy.evaluate(context).allowed
