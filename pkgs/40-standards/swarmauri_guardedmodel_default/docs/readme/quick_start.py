from swarmauri_base.models.ModelBase import ModelBase
from swarmauri_core.guardrails import GuardrailResult, IGuardrail
from swarmauri_guardedmodel_default import GuardedModel


class Echo(ModelBase):
    def predict(self, text):
        return text


class Check(IGuardrail):
    def evaluate(self, context):
        return GuardrailResult(context.input != "restricted")


model = GuardedModel(model=Echo(name="echo"), guardrail=Check())
assert model.name == "echo"
assert model.predict("hello") == "hello"
