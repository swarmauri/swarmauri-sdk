"""Shared wire conversion and payload defaults for billing models."""

from collections.abc import Mapping
from typing import Any

from swarmauri_core.billing import IBillingRecord


def prepare_record(cls, data: Any) -> Any:
    """Translate a provider type and validate nested payloads as typed fields."""
    if not isinstance(data, Mapping):
        return data
    data = dict(data)
    if "type" in data and data["type"] != cls.__name__:
        if "billing_type" in data:
            raise ValueError("Specify only one billing type")
        data["billing_type"] = data.pop("type")
    payload = data.get("payload")
    if "payload" in cls.billing_fields and isinstance(payload, Mapping):
        for key in cls.billing_fields:
            wire = "type" if key == "billing_type" else key
            if key == "payload" or wire not in payload:
                continue
            if key in ("items", "line_items", "entries"):
                if not data.get(key):
                    data[key] = payload[wire]
            elif data.get(key, cls.model_fields[key].default) is None:
                data[key] = payload[wire]
    return data


def resolve(self, field: str, default: Any = None) -> Any:
    """Look up domain data without falling through to component attributes."""
    key = "billing_type" if field == "type" else field
    value = (
        getattr(self, key)
        if key in self.billing_fields
        else (self.model_extra or {}).get(key)
    )
    return self.payload.get(field, default) if value is None else value


def _wire(value):
    if isinstance(value, IBillingRecord):
        return value.to_payload()
    if isinstance(value, Mapping):
        return {key: _wire(item) for key, item in value.items()}
    if isinstance(value, tuple):
        return tuple(_wire(item) for item in value)
    if isinstance(value, list):
        return [_wire(item) for item in value]
    return value


def to_payload(self) -> dict[str, Any]:
    """Keep domain identifiers, aliases and provider extras only."""
    data = {key: getattr(self, key) for key in self.billing_fields}
    data.update(self.model_extra or {})
    if "billing_type" in data:
        data["type"] = data.pop("billing_type")
    return _wire(data)


def record_equal(self, other: object) -> bool:
    return (
        type(self) is type(other) and self.to_payload() == other.to_payload()
    )
