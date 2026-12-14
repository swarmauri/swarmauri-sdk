from swarmauri_core.guardrails import IGuardrail
from swarmauri_core.llms.IPredict import IPredict
from swarmauri_core.models import IModel


class IGuardedModel(IModel, IPredict):
    """A model that checks requests and optionally checks responses."""

    model: IModel
    guardrail: IGuardrail
    output_guardrail: IGuardrail | None
