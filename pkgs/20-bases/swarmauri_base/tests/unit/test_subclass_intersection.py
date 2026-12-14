"""Registration and validation across inherited capabilities."""

from typing import Annotated

import pytest
from pydantic import ValidationError

from swarmauri_base import (
    FullUnion,
    SubclassIntersection,
    SubclassUnion,
    register_model,
    register_type,
)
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


@pytest.mark.unit
@pytest.mark.parametrize("factory", [SubclassUnion, FullUnion])
def test_mixed_annotations_survive_registration(factory):
    @register_model()
    class Model(DynamicBase): ...

    @register_model(mixin=True)
    class Vision: ...

    @register_type()
    class Text(Model): ...

    @register_model()
    class Source(DynamicBase): ...

    @register_model()
    class Request(DynamicBase):
        pair: tuple[factory[Model], SubclassIntersection[Model, Vision]]
        labels: tuple[
            factory[Model], SubclassUnion[Source], Annotated[str, "label"]
        ]

    @register_type()
    class Camera(Model, Vision): ...

    @register_type()
    class File(Source): ...

    request = Request(
        pair=({"type": "Text"}, {"type": "Camera"}),
        labels=({"type": "Camera"}, {"type": "File"}, "front"),
    )
    assert isinstance(request.pair[0], Text)
    assert isinstance(request.pair[1], Camera)
    assert isinstance(request.labels[0], Camera)
    assert isinstance(request.labels[1], File)
    assert Request.model_validate_json(request.model_dump_json()) == request
    with pytest.raises(ValidationError):
        Request(pair=(Camera(), Text()), labels=request.labels)
    if factory is FullUnion:
        assert isinstance(
            Request(pair=(Model(), Camera()), labels=request.labels).pair[0],
            Model,
        )


@pytest.mark.unit
def test_failed_rebuild_rolls_back_registrations(monkeypatch):
    @register_model()
    class Parent(DynamicBase): ...

    @register_type()
    class Existing(Parent): ...

    @register_model()
    class Consumer(DynamicBase):
        item: SubclassUnion[Parent]

    class Other(DynamicBase): ...

    class Candidate(Parent, Other): ...

    def fail(**kwargs):
        raise RuntimeError("failed rebuild")

    with monkeypatch.context() as patch:
        patch.setattr(Other, "model_rebuild", staticmethod(fail))
        with pytest.raises(RuntimeError, match="failed rebuild"):
            register_model()(Other)
        assert "Other" not in DynamicBase._registry
        with pytest.raises(RuntimeError, match="failed rebuild"):
            register_type()(Candidate)
        assert "Other" not in DynamicBase._registry
        assert DynamicBase._subclass_union_getter(Parent) == [Existing]
        assert isinstance(Consumer(item={"type": "Existing"}).item, Existing)
        with pytest.raises(ValidationError):
            Consumer(item={"type": "Candidate"})

    register_type()(Candidate)
    assert isinstance(Consumer(item={"type": "Candidate"}).item, Candidate)
    assert DynamicBase._subclass_union_getter(Parent) == [Existing, Candidate]
    assert DynamicBase._subclass_union_getter(Other) == [Candidate]
