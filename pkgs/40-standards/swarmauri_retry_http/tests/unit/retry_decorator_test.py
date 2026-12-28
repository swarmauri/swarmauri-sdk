import httpx
import pytest

from swarmauri_retry_http import retry_on_status_codes


@pytest.mark.asyncio
@pytest.mark.unit
async def test_retry_async_exhausts_retries():
    call_count = 0

    @retry_on_status_codes([429], max_retries=3, retry_delay=0)
    async def failing():
        nonlocal call_count
        call_count += 1
        request = httpx.Request("GET", "http://test")
        response = httpx.Response(status_code=429, request=request)
        raise httpx.HTTPStatusError(
            "Too Many Requests", request=request, response=response
        )

    with pytest.raises(Exception) as exc_info:
        await failing()

    assert call_count == 3
    assert "failed after 3 retries" in str(exc_info.value)


@pytest.mark.unit
def test_retry_sync_eventual_success():
    call_count = 0

    @retry_on_status_codes([429], max_retries=3, retry_delay=0)
    def sometimes_fails():
        nonlocal call_count
        call_count += 1
        if call_count < 3:
            request = httpx.Request("GET", "http://test")
            response = httpx.Response(status_code=429, request=request)
            raise httpx.HTTPStatusError(
                "Too Many Requests", request=request, response=response
            )
        return "ok"

    assert sometimes_fails() == "ok"
    assert call_count == 3


@pytest.mark.unit
def test_retry_sync_unhandled_status():
    call_count = 0

    @retry_on_status_codes([429], max_retries=3, retry_delay=0)
    def fail():
        nonlocal call_count
        call_count += 1
        request = httpx.Request("GET", "http://test")
        response = httpx.Response(status_code=500, request=request)
        raise httpx.HTTPStatusError(
            "Server Error", request=request, response=response
        )

    with pytest.raises(httpx.HTTPStatusError):
        fail()

    assert call_count == 1


class _Model:
    """Exercise the LLM call patterns without contacting a provider."""

    max_retries = 2
    retry_delay = 0

    def __init__(self, fail_on=1):
        self.calls = []
        self.fail_on = fail_on

    def _read(self, prompt):
        self.calls.append(prompt)
        if len(self.calls) == self.fail_on:
            request = httpx.Request("POST", "https://test.invalid")
            httpx.Response(429, request=request).raise_for_status()
        return prompt.upper()

    @retry_on_status_codes()
    def predict(self, prompt):
        return self._read(prompt)

    @retry_on_status_codes()
    async def apredict(self, prompt):
        return self._read(prompt)

    def batch(self, prompts):
        return [self.predict(prompt) for prompt in prompts]

    async def abatch(self, prompts):
        return [await self.apredict(prompt) for prompt in prompts]

    @retry_on_status_codes()
    def stream(self, prompt):
        for token in prompt:
            yield self._read(token)

    @retry_on_status_codes()
    async def astream(self, prompt):
        for token in prompt:
            yield self._read(token)


@pytest.mark.unit
def test_batch_retries_only_the_failed_prediction():
    model = _Model(fail_on=2)
    assert model.batch(["one", "two"]) == ["ONE", "TWO"]
    assert model.calls == ["one", "two", "two"]


@pytest.mark.unit
@pytest.mark.asyncio
async def test_abatch_retries_only_the_failed_prediction():
    model = _Model(fail_on=2)
    assert await model.abatch(["one", "two"]) == ["ONE", "TWO"]
    assert model.calls == ["one", "two", "two"]


@pytest.mark.unit
def test_stream_retries_before_first_chunk():
    model = _Model()
    stream = model.stream("ab")
    assert model.calls == []
    assert list(stream) == ["A", "B"]
    assert model.calls == ["a", "a", "b"]


@pytest.mark.unit
@pytest.mark.asyncio
async def test_astream_retries_before_first_chunk():
    model = _Model()
    stream = model.astream("ab")
    assert model.calls == []
    assert [chunk async for chunk in stream] == ["A", "B"]
    assert model.calls == ["a", "a", "b"]


@pytest.mark.unit
def test_stream_does_not_replay_partial_output():
    model = _Model(fail_on=2)
    stream = model.stream("ab")
    assert next(stream) == "A"
    with pytest.raises(httpx.HTTPStatusError):
        next(stream)
    assert model.calls == ["a", "b"]


@pytest.mark.unit
@pytest.mark.asyncio
async def test_astream_does_not_replay_partial_output():
    model = _Model(fail_on=2)
    stream = model.astream("ab")
    assert await anext(stream) == "A"
    with pytest.raises(httpx.HTTPStatusError):
        await anext(stream)
    assert model.calls == ["a", "b"]


@pytest.mark.unit
@pytest.mark.asyncio
@pytest.mark.parametrize("method", ["stream", "astream"])
async def test_stream_keeps_http_error_with_one_attempt(method):
    model = _Model()
    model.max_retries = 1
    with pytest.raises(httpx.HTTPStatusError) as error:
        if method == "stream":
            next(model.stream("a"))
        else:
            await anext(model.astream("a"))
    assert error.value.response.status_code == 429
    assert model.calls == ["a"]


@pytest.mark.unit
def test_stream_delegates_and_preserves_return_value():
    closed = []

    @retry_on_status_codes()
    def stream(empty=False):
        try:
            if not empty:
                value = yield None
                try:
                    yield value
                except ValueError:
                    yield "handled"
            return 42
        finally:
            closed.append(True)

    it = stream()
    assert next(it) is None
    assert it.send("ack") == "ack"
    assert it.throw(ValueError()) == "handled"
    for candidate in (it, stream(empty=True)):
        with pytest.raises(StopIteration) as done:
            next(candidate)
        assert done.value.value == 42

    early = stream()
    next(early)
    early.close()
    assert closed == [True] * 3


@pytest.mark.unit
@pytest.mark.asyncio
async def test_astream_delegates_and_closes():
    closed = []

    @retry_on_status_codes()
    async def stream(empty=False):
        try:
            if not empty:
                value = yield None
                try:
                    yield value
                except ValueError:
                    yield "handled"
        finally:
            closed.append(True)

    it = stream()
    assert await anext(it) is None
    assert await it.asend("ack") == "ack"
    assert await it.athrow(ValueError()) == "handled"
    for candidate in (it, stream(empty=True)):
        with pytest.raises(StopAsyncIteration):
            await anext(candidate)

    early = stream()
    await anext(early)
    await early.aclose()
    assert closed == [True] * 3
