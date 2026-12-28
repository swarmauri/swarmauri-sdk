from swarmauri_parameter_default import Parameter

item = Parameter(
    name="document",
    description="Document identifier",
    input_type="string",
    required=True,
)
assert item.get_name() == "document" and item.required
payload = item.model_dump_json()
restored = Parameter.model_validate_json(payload)
assert restored.model_dump() == item.model_dump()
