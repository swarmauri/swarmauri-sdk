import asyncio
import inspect
import logging
import time
from collections.abc import Collection
from contextlib import aclosing, closing
from functools import wraps
from typing import Any, Callable, Optional, Union

import httpx
from swarmauri_base.transports.http_errors import HttpStatusError

RetryCodes = Union[Collection[int], Callable[[Any], Collection[int]]]
RetryValue = Union[int, float, Callable[[Any], int | float]]


def _status_code(error: Exception) -> int:
    if isinstance(error, HttpStatusError):
        return error.status_code
    return error.response.status_code


def _resolve(value: Any, instance: Any, fallback: Any) -> Any:
    if callable(value):
        return value(instance)
    if value is not None:
        return value
    return fallback


def retry_on_status_codes(
    status_codes: Optional[RetryCodes] = None,
    max_retries: Optional[RetryValue] = None,
    retry_delay: Optional[RetryValue] = None,
):
    """Retry sync and async HTTP calls with exponential backoff.

    Streams retry only until the first item is yielded. Once the caller has
    received output, propagate errors instead of replaying that output.
    """

    def retry_call(
        func: Callable[..., Any], *, preserve_status: bool = False
    ) -> Callable[..., Any]:
        @wraps(func)
        async def async_wrapper(*args: Any, **kwargs: Any) -> Any:
            instance = args[0] if args else None
            if getattr(instance, "_retry_owned_by_transport", False):
                return await func(*args, **kwargs)
            resolved_codes = set(
                _resolve(
                    status_codes,
                    instance,
                    getattr(instance, "retryable_status_codes", {429}),
                )
            )
            resolved_retries = int(
                _resolve(
                    max_retries,
                    instance,
                    getattr(instance, "max_retries", 3),
                )
            )
            resolved_delay = float(
                _resolve(
                    retry_delay,
                    instance,
                    getattr(instance, "retry_delay", 2),
                )
            )
            last_exception = None
            attempt = 0
            while attempt < resolved_retries:
                try:
                    return await func(*args, **kwargs)
                except (httpx.HTTPStatusError, HttpStatusError) as e:
                    status_code = _status_code(e)
                    if status_code in resolved_codes:
                        attempt += 1
                        last_exception = e
                        if attempt == resolved_retries:
                            if preserve_status:
                                raise
                            break
                        backoff_time = resolved_delay * (2 ** (attempt - 1))
                        logging.warning(
                            f"Retry attempt {attempt}/{resolved_retries}: "
                            f"Received HTTP {status_code} for "
                            f"{func.__name__}. "
                            f"Retrying in {backoff_time:.2f} seconds. "
                            f"Original error: {e!s}"
                        )
                        await asyncio.sleep(backoff_time)
                    else:
                        raise

            if last_exception:
                error_message = (
                    f"Request to {func.__name__} failed after "
                    f"{resolved_retries} retries. Last encountered status "
                    f"code: {_status_code(last_exception)}. Last "
                    f"error details: {last_exception}"
                )
                logging.error(error_message)
                raise Exception(error_message) from last_exception
            raise RuntimeError(
                f"Unexpected error in retry mechanism for {func.__name__}"
            )

        @wraps(func)
        def sync_wrapper(*args: Any, **kwargs: Any) -> Any:
            instance = args[0] if args else None
            if getattr(instance, "_retry_owned_by_transport", False):
                return func(*args, **kwargs)
            resolved_codes = set(
                _resolve(
                    status_codes,
                    instance,
                    getattr(instance, "retryable_status_codes", {429}),
                )
            )
            resolved_retries = int(
                _resolve(
                    max_retries,
                    instance,
                    getattr(instance, "max_retries", 3),
                )
            )
            resolved_delay = float(
                _resolve(
                    retry_delay,
                    instance,
                    getattr(instance, "retry_delay", 2),
                )
            )
            last_exception = None
            attempt = 0
            while attempt < resolved_retries:
                try:
                    return func(*args, **kwargs)
                except (httpx.HTTPStatusError, HttpStatusError) as e:
                    status_code = _status_code(e)
                    if status_code in resolved_codes:
                        attempt += 1
                        last_exception = e
                        if attempt == resolved_retries:
                            if preserve_status:
                                raise
                            break
                        backoff_time = resolved_delay * (2 ** (attempt - 1))
                        logging.warning(
                            f"Retry attempt {attempt}/{resolved_retries}: "
                            f"Received HTTP {status_code} for "
                            f"{func.__name__}. "
                            f"Retrying in {backoff_time:.2f} seconds. "
                            f"Original error: {e!s}"
                        )
                        time.sleep(backoff_time)
                    else:
                        raise

            if last_exception:
                error_message = (
                    f"Request to {func.__name__} failed after "
                    f"{resolved_retries} retries. Last encountered status "
                    f"code: {_status_code(last_exception)}. Last "
                    f"error details: {last_exception}"
                )
                logging.error(error_message)
                raise Exception(error_message) from last_exception
            raise RuntimeError(
                f"Unexpected error in retry mechanism for {func.__name__}"
            )

        # Check if the function is async or sync and return appropriate wrapper
        return (
            async_wrapper
            if inspect.iscoroutinefunction(func)
            else sync_wrapper
        )

    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        # Creating a generator does not start the request. Retry the first
        # iteration, then consume the rest outside the retry loop.
        if inspect.isgeneratorfunction(func):

            @wraps(func)
            def start(*args: Any, **kwargs: Any) -> tuple[Any, Any]:
                stream = func(*args, **kwargs)
                try:
                    return stream, next(stream)
                except StopIteration as done:
                    return None, done.value

            retry_start = retry_call(start, preserve_status=True)

            @wraps(func)
            def stream_wrapper(*args: Any, **kwargs: Any) -> Any:
                stream, item = retry_start(*args, **kwargs)
                if stream is None:
                    return item
                with closing(stream):
                    while True:
                        try:
                            try:
                                value = yield item
                            except GeneratorExit:
                                raise
                            except BaseException as exc:
                                item = stream.throw(exc)
                            else:
                                item = stream.send(value)
                        except StopIteration as done:
                            return done.value

            return stream_wrapper

        if inspect.isasyncgenfunction(func):

            @wraps(func)
            async def astart(*args: Any, **kwargs: Any) -> tuple[Any, Any]:
                stream = func(*args, **kwargs)
                try:
                    return stream, await anext(stream)
                except StopAsyncIteration:
                    return None, None

            retry_astart = retry_call(astart, preserve_status=True)

            @wraps(func)
            async def astream_wrapper(*args: Any, **kwargs: Any) -> Any:
                stream, item = await retry_astart(*args, **kwargs)
                if stream is None:
                    return
                async with aclosing(stream):
                    while True:
                        try:
                            try:
                                value = yield item
                            except GeneratorExit:
                                raise
                            except BaseException as exc:
                                item = await stream.athrow(exc)
                            else:
                                item = await stream.asend(value)
                        except StopAsyncIteration:
                            return

            return astream_wrapper

        return retry_call(func)

    return decorator
