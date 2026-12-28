import pytest
from swarmauri_invocationendpoint_default.codec import (
    decode_request,
    decode_result,
    encode_result,
)
from swarmauri_invocationrecords_default import InvocationResult


@pytest.mark.unit
def test_response_correlation():
    body = encode_result(InvocationResult("id", "ok"))
    assert decode_result(body, "id").value == "ok"
    with pytest.raises(ValueError):
        decode_result(body, "other")
    with pytest.raises(ValueError):
        decode_request(b"{}")
