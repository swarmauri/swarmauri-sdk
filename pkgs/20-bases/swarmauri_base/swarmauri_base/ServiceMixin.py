"""Mixin providing service metadata fields."""

from uuid import uuid4

from pydantic import BaseModel, Field

from swarmauri_base.DynamicBase import DynamicBase


def generate_id() -> str:
    """Return a new unique identifier."""

    return str(uuid4())


class _Identity(BaseModel):
    """Generate an identity independently of service ownership metadata."""

    id: str = Field(default_factory=generate_id)


@DynamicBase.register_model(mixin=True)
class ServiceMixin(_Identity):
    """Keep the public service fields and identity compatible with existing models."""

    members: list[str] | None = None
    owners: list[str] | None = None
    host: str | None = None
