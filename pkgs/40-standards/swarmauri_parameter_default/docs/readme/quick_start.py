from swarmauri_parameter_default import Parameter

item = Parameter(
    name="document",
    description="Document identifier",
    input_type="string",
    required=True,
)
assert item.get_name() == "document" and item.required
