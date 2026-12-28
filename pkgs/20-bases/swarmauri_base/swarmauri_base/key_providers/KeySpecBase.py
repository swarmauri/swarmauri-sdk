"""Parameters for key creation or import."""

from typing import Literal, Self
from swarmauri_base.key_providers.enums import KeyClass, KeyAlg
from swarmauri_base.crypto.enums import KeyUse, ExportPolicy
from pydantic import ConfigDict
from swarmauri_core.key_providers import IKeySpec
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class KeySpecBase(IKeySpec, ComponentBase):
    """Parameters for key creation or import."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["KeySpecBase"] = "KeySpecBase"
    resource: Literal["KeySpec"] = ResourceTypes.KEY_SPEC.value
    klass: KeyClass
    alg: KeyAlg
    uses: tuple[KeyUse, ...]
    export_policy: ExportPolicy
    encoding: str | None = None
    private_format: str | None = None
    public_format: str | None = None
    encryption: str | None = None
    size_bits: int | None = None
    label: str | None = None
    tags: dict[str, object] | None = None

    def __init__(self, *args, **data):
        bind_fields(IKeySpec, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "klass": self.klass,
            "alg": self.alg,
            "uses": self.uses,
            "export_policy": self.export_policy,
            "encoding": self.encoding,
            "private_format": self.private_format,
            "public_format": self.public_format,
            "encryption": self.encryption,
            "size_bits": self.size_bits,
            "label": self.label,
            "tags": self.tags,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IKeySpec, self
        ) == identity(IKeySpec, other)

    def __hash__(self):
        return hash(identity(IKeySpec, self))
