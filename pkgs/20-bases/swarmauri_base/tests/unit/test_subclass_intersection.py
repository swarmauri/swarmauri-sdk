"""Registration and validation across inherited capabilities."""

import pytest
from pydantic import ValidationError

from swarmauri_base import SubclassIntersection, register_model, register_type
from swarmauri_base.DynamicBase import DynamicBase


@pytest.fixture(autouse=True)
def isolated_registry(monkeypatch):
    monkeypatch.setattr(DynamicBase, "_registry", {})


@pytest.mark.unit
def test_late_registration_and_discrimination():
    @register_model()
    class Model(DynamicBase): ...

    @register_model(mixin=True)
    class Vision: ...

    @register_model()
    class Request(DynamicBase):
        model: SubclassIntersection[Model, Vision]
        alternatives: list[SubclassIntersection[Model, Vision]]

    @register_type()
    class Text(Model): ...

    with pytest.raises(ValidationError, match="No registered subtype"):
        Request(model=Text(), alternatives=[])
    assert Request.model_json_schema()["properties"]["model"]["not"] == {}

    @register_type()
    class Camera(Model, Vision): ...

    assert isinstance(
        Request(model={"type": "Camera"}, alternatives=[]).model, Camera
    )

    @register_type()
    class Scanner(Camera): ...

    request = Request(model=Camera(), alternatives=[{"type": "Scanner"}])
    assert isinstance(request.alternatives[0], Scanner)
    assert Request.model_validate_json(request.model_dump_json()) == request
    schema = Request.model_json_schema()["properties"]["model"]
    assert set(schema["discriminator"]["mapping"]) == {"Camera", "Scanner"}
    assert DynamicBase._registry["Vision"]["subtypes"] == {}
    assert DynamicBase._subclass_union_getter(Model) == [Text, Camera, Scanner]
    for invalid in [Text(), {"type": "Text"}, {"type": "Unknown"}]:
        with pytest.raises(ValidationError):
            Request(model=invalid, alternatives=[])


@pytest.mark.unit
def test_multiple_bases_and_explicit_scope():
    @register_model()
    class Parent(DynamicBase): ...

    class Left(Parent): ...

    @register_model()
    class Right(DynamicBase): ...

    @register_type()
    class Both(Left, Right): ...

    @register_type(resource_type=Right)
    class Scoped(Left, Right): ...

    assert DynamicBase._subclass_union_getter(Left) == [Both]
    assert DynamicBase._subclass_union_getter(Parent) == [Both]
    assert DynamicBase._subclass_union_getter(Right) == [Both, Scoped]


@pytest.mark.unit
def test_plain_base_and_explicit_mixin():
    class Resource: ...

    @register_model(mixin=True)
    class Capability: ...

    @register_type(resource_type=[Resource, Capability])
    class Concrete(DynamicBase, Resource, Capability): ...

    assert DynamicBase._subclass_union_getter(Resource) == [Concrete]
    assert DynamicBase._subclass_union_getter(Capability) == []
    assert "DynamicBase" not in DynamicBase._registry
