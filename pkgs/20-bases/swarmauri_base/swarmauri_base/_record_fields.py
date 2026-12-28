"""Value semantics for frozen SDK records, independent of SDK metadata."""

from inspect import get_annotations
from functools import cache


@cache
def domain_fields(contract: type) -> tuple[str, ...]:
    """The contract declares domain fields in their original constructor order."""
    return tuple(get_annotations(contract))


def bind_fields(contract: type, args: tuple, data: dict) -> None:
    """Merge legacy positional arguments into named model input."""
    fields = domain_fields(contract)
    if len(args) > len(fields):
        raise TypeError(f"Expected at most {len(fields)} positional values")
    for key, value in zip(fields, args, strict=False):
        if key in data:
            raise TypeError(f"Duplicate field {key}")
        data[key] = value


def identity(contract: type, instance: object) -> tuple:
    """Keep logger configuration and component metadata out of equality."""
    return tuple(getattr(instance, key) for key in domain_fields(contract))


def payload_value(value):
    """Project nested execution state and result values onto the wire."""
    from dataclasses import fields, is_dataclass

    if callable(getattr(value, "to_payload", None)):
        return value.to_payload()
    if is_dataclass(value) and not isinstance(value, type):
        return {
            f.name: payload_value(getattr(value, f.name))
            for f in fields(value)
        }
    if isinstance(value, dict):
        return {k: payload_value(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return type(value)(payload_value(v) for v in value)
    return value
