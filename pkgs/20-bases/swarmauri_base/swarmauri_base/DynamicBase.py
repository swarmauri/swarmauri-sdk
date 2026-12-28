"""
DynamicBase module.

This module defines the DynamicBase class, which serves as the base class for
all components.
It provides a unified registry for model types and supports dynamic
deserialization using a custom
UnionFactory. The class also includes methods to update model annotations and
rebuild models
based on the unified registry.

All classes and methods in this module use Spacy-style docstrings.
"""

import builtins
import functools
from collections.abc import Callable
from contextlib import ExitStack, contextmanager
from threading import Lock
from typing import (
    Annotated,
    Any,
    ClassVar,
    Literal,
    TypeVar,
    Union,
    get_args,
    get_origin,
)

from pydantic import BaseModel, ConfigDict, Field
from swarmauri_typing import (
    IntersectionFactory,
    IntersectionFactoryMetadata,
    UnionFactory,
    UnionFactoryMetadata,
)
from pydantic_core import core_schema

from swarmauri_base.glogging import glogger

T = TypeVar("T", bound="DynamicBase")
M = TypeVar("M")


class DynamicBase(BaseModel):
    """
    Base class for all components.

    This class provides a unified registry mapping model names to their
    corresponding model classes
    and subtypes. It integrates a custom UnionFactory to support dynamic
    deserialization of models
    with union types and updates model annotations accordingly.

    Attributes:
        type (Literal["DynamicBase"]): The type identifier for the model.
    """

    # Unified registry mapping model names to a dict with "model_cls" and
    # "subtypes"
    _registry: ClassVar[dict[str, dict[str, Any]]] = {}
    _subclass_union_factory: ClassVar[UnionFactory | None] = None
    _full_union_factory: ClassVar[UnionFactory | None] = None
    _lock: ClassVar[Lock] = Lock()
    _type: ClassVar[str] = "DynamicBase"

    # Instance-attribute type (to support deserialization)
    type: Literal["DynamicBase"] = "DynamicBase"

    model_config = ConfigDict(arbitrary_types_allowed=True)

    def __init_subclass__(cls, **kwargs):
        """Initialize a subclass of ``DynamicBase``.

        ``pydantic`` version 2 is strict about field overrides.  Tests in this
        repository dynamically create subclasses that simply assign ``type =
        "Dummy"`` without providing a type annotation.  When ``BaseModel``
        processes such a class it raises a ``PydanticUserError`` because the
        ``type`` field on ``DynamicBase`` is annotated.  To remain backwards
        compatible we inject the appropriate annotation before calling
        ``BaseModel.__init_subclass__``.

        Parameters
        ----------
        **kwargs : Any
            Additional keyword arguments passed to the superclass.
        """
        # Ensure the ``type`` annotation exists before ``BaseModel`` processes
        # the subclass.  If the subclass already defines an annotation we leave
        # it untouched.
        annotations = dict(getattr(cls, "__annotations__", {}))
        annotations.setdefault("type", Literal[cls.__name__])
        cls.__annotations__ = annotations
        cls.type = cls.__name__
        cls._type = cls.__name__

        super().__init_subclass__(**kwargs)

    ###############################################################
    # _subclass_union_factory methods
    ###############################################################

    @classmethod
    def _get_subclass_union_factory(cls) -> UnionFactory:
        """
        Retrieve the UnionFactory associated with this class.

        Returns:
            UnionFactory: The union factory for dynamic model resolution.
        """
        return cls._subclass_union_factory

    @classmethod
    def _set_subclass_union_factory(cls) -> None:
        """
        Set up the UnionFactory for the class.

        This method initializes the UnionFactory with a bound function to
        retrieve unified subclasses
        and applies an annotation extender to use a discriminator field 'type'.
        """
        cls._subclass_union_factory = UnionFactory(
            bound=cls._subclass_union_getter,
            name="subclass_union",
            annotation_extenders=[Field(discriminator="type")],
        )

    @staticmethod
    def _subclass_union_getter(
        parent_cls: Union[str, builtins.type["DynamicBase"]],
    ) -> list[builtins.type["DynamicBase"]]:
        """
        Retrieve registered subclasses for a given parent class.

        Parameters:
            parent_cls (Union[str, Type[DynamicBase]]): The parent class or its
            name.

        Returns:
            List[Type[DynamicBase]]: A list of registered subclass types.
        """
        if isinstance(parent_cls, str):
            model_name = parent_cls
        else:
            model_name = parent_cls.__name__
        entry = DynamicBase._registry.get(model_name)
        if not entry:
            return []
        return list(entry["subtypes"].values())

    ###############################################################
    # _full_union_factory methods
    ###############################################################

    @classmethod
    def _get_full_union_factory(cls) -> UnionFactory:
        """
        Retrieve the UnionFactory associated with this class.

        Returns:
            UnionFactory: The union factory for dynamic model resolution.
        """
        return cls._full_union_factory

    @classmethod
    def _set_full_union_factory(cls) -> None:
        """
        Set up the UnionFactory for the class.

        This method initializes the UnionFactory with a bound function to
        retrieve unified subclasses
        and applies an annotation extender to use a discriminator field 'type'.
        """
        cls._full_union_factory = UnionFactory(
            bound=cls._full_union_getter,
            name="full_union",
            annotation_extenders=[Field(discriminator="type")],
        )

    @staticmethod
    def _full_union_getter(
        parent_cls: Union[str, builtins.type["DynamicBase"]],
    ) -> list[builtins.type["DynamicBase"]]:
        """
        Retrieve registered subclasses for a given parent class.

        Parameters:
            parent_cls (Union[str, Type[DynamicBase]]): The parent class or its
            name.

        Returns:
            List[Type[DynamicBase]]: A list of registered subclass types.
        """
        if isinstance(parent_cls, str):
            model_name = parent_cls
        else:
            model_name = parent_cls.__name__
        entry = DynamicBase._registry.get(model_name)
        if not entry:
            # Fallback: if no registry entry exists, include the parent if
            # possible.
            return [parent_cls] if isinstance(parent_cls, type) else []
        # Parent first, then its subtypes.
        return [entry["model_cls"]] + list(entry["subtypes"].values())

    ###############################################################
    # Annotation Update Helpers
    ##############################################################

    @classmethod
    def _collect_union_field_updates(
        cls, model_class: builtins.type[BaseModel]
    ) -> dict[str, Any]:
        """
        Traverse the model's MRO to collect union-annotated field updates.
        This ensures that inherited union fields are considered.
        """
        union_fields = {}
        # Traverse the MRO from the base upward so that more derived classes
        # override earlier ones.
        for base in reversed(model_class.__mro__):
            if base is object:
                continue
            annotations = getattr(base, "__annotations__", {})
            for field_name, field_annotation in annotations.items():
                if isinstance(field_annotation, str):
                    # Pydantic resolves postponed annotations and lifts
                    # Annotated metadata onto the field during construction.
                    field = model_class.model_fields.get(field_name)
                    if field is not None:
                        field_annotation = field.rebuild_annotation()
                if cls._field_contains_subclass_union(field_annotation):
                    union_fields[field_name] = (
                        cls._update_annotation_recursively(field_annotation)
                    )
                else:
                    # A concrete field or protocol shadows the parent union.
                    union_fields.pop(field_name, None)
        return union_fields

    @classmethod
    @functools.cache
    def _field_contains_subclass_union(cls, field_annotation) -> bool:
        """Only registry unions need their member lists refreshed."""
        origin = get_origin(field_annotation)
        args = get_args(field_annotation)
        if origin is Annotated:
            return any(
                isinstance(arg, UnionFactoryMetadata) for arg in args[1:]
            )
        return origin in (Union, list, dict, set, tuple) and any(
            cls._field_contains_subclass_union(arg) for arg in args
        )

    @classmethod
    def _update_annotation_recursively(cls, annotation) -> Any:
        """Resolve each union independently and preserve sibling types."""
        if not cls._field_contains_subclass_union(annotation):
            return annotation

        origin = get_origin(annotation)
        args = get_args(annotation)
        if origin is Annotated:
            metadata = next(
                arg
                for arg in args[1:]
                if isinstance(arg, UnionFactoryMetadata)
            )
            factory = (
                cls._full_union_factory
                if metadata.name == "full_union"
                else cls._subclass_union_factory
            )
            return factory[metadata.data]

        updated = tuple(
            cls._update_annotation_recursively(arg) for arg in args
        )
        return origin[updated]

    @classmethod
    def _registered_models(cls):
        """Keep insertion order and deduplicate multiple registrations."""
        models = {}
        for entry in cls._registry.values():
            if entry.get("mixin"):
                continue
            base = entry["model_cls"]
            if base is not BaseModel and issubclass(base, BaseModel):
                models[base] = None
            for subtype in entry["subtypes"].values():
                models[subtype] = None
        return models

    @staticmethod
    def _schema_dependencies(model):
        """Read resolved fields, including metadata lifted out of Annotated."""
        parents = set()
        nested = set()
        intersection = False
        pending = []
        for field in model.model_fields.values():
            pending.append(field.annotation)
            pending.extend(field.metadata)
        while pending:
            item = pending.pop()
            if isinstance(item, UnionFactoryMetadata):
                parents.add(item.data)
            elif isinstance(item, IntersectionFactoryMetadata):
                intersection = True
            elif isinstance(item, type) and issubclass(item, BaseModel):
                nested.add(item)
            else:
                pending.extend(get_args(item))
        return parents, nested, intersection

    @classmethod
    def _recreate_models(cls, previous=None, changed=None):
        """Rebuild affected schemas before the models that embed them.

        Registrations only append. No dependency cache survives a rollback,
        a registry replacement or resolution of a forward reference.
        """
        models = cls._registered_models()
        dirty = set()
        dependencies = {}
        consumers = {}
        for model in models:
            parents, nested, intersection = cls._schema_dependencies(model)
            # Resolved annotations still contain the old union. Include
            # newly registered members before building the enclosing schema.
            for name in parents:
                entry = cls._registry.get(name)
                if entry:
                    nested.update(entry["subtypes"].values())
            dependencies[model] = nested
            for child in nested:
                consumers.setdefault(child, set()).add(model)
            if (
                previous is None
                or model not in previous
                or not model.__pydantic_complete__
                or parents.intersection(changed)
                or (intersection and changed)
            ):
                dirty.add(model)

        pending = list(dirty)
        while pending:
            for consumer in consumers.get(pending.pop(), ()):
                if consumer not in dirty:
                    dirty.add(consumer)
                    pending.append(consumer)

        def refresh(model):
            if model not in dirty:
                return
            dirty.remove(model)  # Break recursive model cycles.
            for child in dependencies[model]:
                refresh(child)
            for name, updated in cls._collect_union_field_updates(
                model
            ).items():
                if name in model.model_fields:
                    model.model_fields[name].annotation = updated
            # Forward references can remain unresolved until later imports.
            model.model_rebuild(force=True, raise_errors=False)

        for model in models:
            refresh(model)

    @classmethod
    @contextmanager
    def _registration(cls):
        """Undo new entries before restoring schemas on a failed rebuild."""
        with cls._lock, ExitStack() as rollback:
            previous = cls._registered_models()
            # A new namespace or appended subtype invalidates its unions.
            sizes = {
                key: len(entry["subtypes"])
                for key, entry in cls._registry.items()
            }
            yield rollback
            try:
                changed = {
                    key
                    for key, entry in cls._registry.items()
                    if sizes.get(key) != len(entry["subtypes"])
                }
                cls._recreate_models(previous, changed)
            except Exception:
                rollback.close()
                try:
                    cls._recreate_models()
                except Exception:
                    glogger.exception(
                        "Failed to restore previous model schemas"
                    )
                raise
            rollback.pop_all()

    ###############################################################
    # Registration Decorators
    ###############################################################

    @classmethod
    def register_model(
        cls,
        *,
        mixin: bool = False,
    ) -> Callable[[builtins.type[M]], builtins.type[M]]:
        """
        Register a model, or a constraint-only mixin with no subtype namespace.

        Returns:
            Callable: A decorator function that registers the model class.
        """

        def decorator(model_cls: builtins.type[M]) -> builtins.type[M]:
            """Register ``model_cls`` as a base model."""
            with DynamicBase._registration() as rollback:
                model_name = model_cls.__name__
                if model_name in cls._registry:
                    glogger.warning(
                        "Skipping duplicate model '%s'.",
                        model_name,
                    )
                    return model_cls

                cls._registry[model_name] = {
                    "model_cls": model_cls,
                    "mixin": mixin,
                    "subtypes": {},
                }
                rollback.callback(cls._registry.pop, model_name)
                glogger.debug("Registered base model '%s'.", model_name)
            return model_cls

        return decorator

    @classmethod
    def register_type(
        cls,
        resource_type: Union[builtins.type[T], list[builtins.type[T]]]
        | None = None,
        type_name: str | None = None,
    ) -> Callable[
        [builtins.type["DynamicBase"]], builtins.type["DynamicBase"]
    ]:
        """
        Decorator to register a subtype under one or more base models in the
        unified registry.

        Parameters:
            resource_type (Optional[Union[Type[T], List[Type[T]]]]):
                The base model(s) under which to register the subtype. If None,
                direct bases and registered ancestors are used. Mixins
                participate in constraints but never own subtype entries.
            type_name (Optional[str]): An optional custom type name for the
            subtype.

        Returns:
            Callable: A decorator function that registers the subtype.
        """

        def decorator(subclass: type["DynamicBase"]):
            """Register ``subclass`` as a subtype."""
            if resource_type is None:
                resource_types = [
                    base
                    for base in subclass.__mro__[1:]
                    if base not in (DynamicBase, BaseModel, object)
                    and (
                        base in subclass.__bases__
                        or cls._registry.get(base.__name__, {}).get(
                            "model_cls"
                        )
                        is base
                    )
                ]
            elif not isinstance(resource_type, list):
                resource_types = [resource_type]
            else:
                resource_types = resource_type

            with DynamicBase._registration() as rollback:
                for rt in resource_types:
                    if not issubclass(subclass, rt):
                        raise TypeError(
                            f"'{subclass.__name__}' must be a subclass of "
                            f"'{rt.__name__}'."
                        )
                    if cls._registry.get(rt.__name__, {}).get("mixin"):
                        continue
                    final_type_name = type_name or getattr(
                        subclass, "_type", subclass.__name__
                    )
                    base_model_name = rt.__name__

                    if base_model_name not in cls._registry:
                        cls._registry[base_model_name] = {
                            "model_cls": rt,
                            "subtypes": {},
                        }
                        rollback.callback(cls._registry.pop, base_model_name)
                        glogger.debug(
                            "Created new registry entry for base model '%s'.",
                            base_model_name,
                        )

                    subtypes_dict = cls._registry[base_model_name]["subtypes"]
                    if final_type_name in subtypes_dict:
                        glogger.warning(
                            "Skipping duplicate type '%s' under '%s'.",
                            final_type_name,
                            base_model_name,
                        )
                        continue

                    subtypes_dict[final_type_name] = subclass
                    rollback.callback(subtypes_dict.pop, final_type_name)
                    glogger.debug(
                        "Registered '%s' as '%s' under '%s'.",
                        subclass.__name__,
                        final_type_name,
                        base_model_name,
                    )

            return subclass

        return decorator


###########################################
# Registry-backed annotations
###########################################
def _registered_subtypes():
    """Yield registered subtypes across all namespaces."""
    for entry in DynamicBase._registry.values():
        yield from entry["subtypes"].values()


class _SubclassConstraints(IntersectionFactoryMetadata):
    """Resolve the intersection again whenever Pydantic rebuilds a model."""

    def __get_pydantic_core_schema__(self, source, handler):
        matches = self.matches(_registered_subtypes())
        if not matches:
            return core_schema.no_info_plain_validator_function(
                self._reject,
            )
        return handler.generate_schema(
            Annotated[Union[matches], Field(discriminator="type")]
        )

    def __get_pydantic_json_schema__(self, schema, handler):
        if schema["type"] == "function-plain":
            # No JSON value can satisfy an empty intersection.
            return {"not": {}}
        return handler(schema)

    def _reject(self, value):
        names = ", ".join(base.__name__ for base in self.classes)
        raise ValueError(f"No registered subtype satisfies {names}")


SubclassIntersection = IntersectionFactory(
    _registered_subtypes, _SubclassConstraints
)
DynamicBase._set_subclass_union_factory()
DynamicBase._set_full_union_factory()
SubclassUnion = DynamicBase._get_subclass_union_factory()
FullUnion = DynamicBase._get_full_union_factory()

###########################################
# Exports: Subclass Union
###########################################
register_type = DynamicBase.register_type
register_model = DynamicBase.register_model
