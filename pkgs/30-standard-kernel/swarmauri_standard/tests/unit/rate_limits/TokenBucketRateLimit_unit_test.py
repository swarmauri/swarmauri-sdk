import time
from unittest.mock import patch

import pytest
from swarmauri_base.ComponentBase import ResourceTypes

from swarmauri_standard.rate_limits.TokenBucketRateLimit import (
    TokenBucketRateLimit,
)


@pytest.fixture
def rate_limit():
    return TokenBucketRateLimit(capacity=2, refill_rate=1)


@pytest.mark.unit
def test_ubc_resource(rate_limit):
    assert rate_limit.resource == ResourceTypes.RATE_LIMIT.value


@pytest.mark.unit
def test_ubc_type(rate_limit):
    assert rate_limit.type == "TokenBucketRateLimit"


@pytest.mark.unit
def test_serialization(rate_limit):
    assert (
        rate_limit.id
        == TokenBucketRateLimit.model_validate_json(
            rate_limit.model_dump_json()
        ).id
    )


@pytest.mark.unit
def test_allow_tokens(rate_limit):
    assert rate_limit.allow()
    assert rate_limit.available_tokens() <= 1
    assert not rate_limit.allow(2)
    time.sleep(1.1)
    assert rate_limit.allow(2)


@pytest.mark.unit
def test_zero_refill_consumes_and_exhausts_without_sleep():
    bucket = TokenBucketRateLimit(capacity=2, refill_rate=0)
    assert bucket.available_tokens() == 2
    assert bucket.allow(2)
    assert bucket.available_tokens() == 0
    assert not bucket.allow(1)
    assert bucket.available_tokens() == 0


@pytest.mark.unit
def test_negative_tokens_are_rejected_on_empty_bucket():
    bucket = TokenBucketRateLimit(capacity=2, refill_rate=0)
    assert bucket.allow(2)
    assert bucket.available_tokens() == 0
    with pytest.raises(ValueError):
        bucket.allow(-1)
    assert bucket.available_tokens() == 0
    assert not bucket.allow(1)
    assert bucket.available_tokens() == 0


@pytest.mark.unit
def test_negative_tokens_are_rejected_on_partially_filled_bucket():
    bucket = TokenBucketRateLimit(capacity=2, refill_rate=0)
    assert bucket.allow(1)
    assert bucket.available_tokens() == 1
    with pytest.raises(ValueError):
        bucket.allow(-1)
    assert bucket.available_tokens() == 1
    assert bucket.allow(1)
    assert bucket.available_tokens() == 0
    assert not bucket.allow(1)


@pytest.mark.unit
def test_zero_tokens_does_not_consume_or_credit():
    bucket = TokenBucketRateLimit(capacity=2, refill_rate=0)
    assert bucket.available_tokens() == 2
    assert bucket.allow(0)
    assert bucket.available_tokens() == 2
    assert bucket.allow(2)
    assert bucket.available_tokens() == 0
    assert bucket.allow(0)
    assert bucket.available_tokens() == 0


@pytest.mark.unit
def test_zero_and_negative_requests_leave_refill_pending(monkeypatch):
    bucket = TokenBucketRateLimit(capacity=2, refill_rate=1)
    now = time.time()
    monkeypatch.setattr(time, "time", lambda: now)
    assert bucket.allow(2)
    now += 1
    with patch.object(TokenBucketRateLimit, "refill", autospec=True) as refill:
        assert bucket.allow(0)
        with pytest.raises(ValueError, match="non-negative"):
            bucket.allow(-1)
        refill.assert_not_called()
    assert bucket.available_tokens() == 1
    assert bucket.allow(1)
    assert not bucket.allow(1)
