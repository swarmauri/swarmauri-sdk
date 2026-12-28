from typing import (
    Type,
    TypeVar,
    Callable,
    List,
    Union,
    Any,
    Annotated,
    Optional,
)

T = TypeVar("T")


class UnionFactoryMetadata:
    """
    Stores any metadata related to the union created by 'UnionFactory'.
    You can store anything you like in here (e.g., the original input
    or other context data).
    """

    def __init__(self, data: Any, name: Optional[str] = None):
        self.data = data
        self.name = name or self.__class__.__name__

    def __repr__(self):
        # Return a more 'developer-focused' string, e.g.:
        return f"UnionFactoryMetadata(name={self.name!r}, data={self.data!r})"


class UnionFactory:
    """
    A configurable factory for creating Annotated Union types.

    This can be used for many scenarios—e.g., uniting a set of classes
    discovered dynamically, or enumerating a set of allowed types
    based on a function you supply.
    """

    def __init__(
        self,
        bound: Callable[[str], List[type]],
        name: Optional[str] = None,
        annotation_extenders: Optional[List[Any]] = None,
    ):
        """
        :param bound:
            Receives a class name or the supplied string key and returns
            the candidate classes. The caller owns membership policy.
        :param annotation_extenders:
            A list of metadata items to be appended (in order) to the final
            Annotated[...] union (beyond the default UnionFactoryMetadata).
        """
        self.name = name or self.__class__.__name__
        self._union_types_getter = bound
        self._annotation_extenders = annotation_extenders or []
        self._last_metadata: Optional[UnionFactoryMetadata] = None

    def _add_metadata(self, annotated_type: Any, new_metadata: Any) -> Any:
        """Annotated flattens nested metadata in inner-to-outer order."""
        return Annotated[annotated_type, new_metadata]

    def __getitem__(self, input_data: Union[Type[T], str]) -> Any:
        """
        Usage example:
          union_factory = UnionFactory(getter, annotation_extenders=[meta])
          MyUnion = union_factory[MyParentClassOrOtherInput]

        Returns:
          An Annotated[...] union (or Annotated[Any, ...]) with:
            • A UnionFactoryMetadata object recording the lookup key
            • Any additional metadata from 'annotation_extenders'
        """

        if isinstance(input_data, str):
            model_name = input_data
        else:
            model_name = input_data.__name__

        union_members = self._union_types_getter(model_name)

        # Reuse only the label so typing.Annotated can reuse equal types.
        # Always query current members, including after registry rollback.
        metadata = self._last_metadata
        if (
            metadata is None
            or metadata.data != model_name
            or metadata.name != self.name
        ):
            metadata = UnionFactoryMetadata(data=model_name, name=self.name)
            self._last_metadata = metadata

        # If no types are returned, fall back to Annotated[Any,
        # UnionFactoryMetadata]
        if not union_members:
            final_annotated = Annotated[Any, metadata]
        else:
            union_type = Union[tuple(union_members)]
            final_annotated = Annotated[
                union_type,
                metadata,
            ]

            # Add any additional metadata
            for extension in self._annotation_extenders:
                final_annotated = self._add_metadata(
                    final_annotated, extension
                )

        return final_annotated
