"""Third-party community adapter for Context.dev's hosted search API."""

import json
import zlib
from typing import Any, Literal
from urllib.parse import urlsplit

import httpx
from pydantic import ConfigDict, Field, SecretStr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_parameter_default.Parameter import Parameter

# Largest decoded response body accepted from the provider (2 MiB).
MAX_RESPONSE_BYTES = 2 * 1024 * 1024


def _read_body(response: httpx.Response) -> bytes | None:
    """Read a streamed body, or return None once it exceeds the limit.

    ``Response.iter_bytes`` decompresses a whole network chunk at once, so a
    small gzip response could expand far beyond the limit before a check.
    """
    encoding = response.headers.get("Content-Encoding", "").strip().lower()
    if encoding not in ("", "identity", "gzip"):
        raise httpx.DecodingError("Unsupported content encoding.")
    decoder = zlib.decompressobj(wbits=31) if encoding == "gzip" else None
    body = bytearray()
    for chunk in response.iter_raw():
        if decoder and decoder.eof and chunk:
            raise httpx.DecodingError("Unexpected data after gzip stream.")
        room = MAX_RESPONSE_BYTES + 1 - len(body)
        body += decoder.decompress(chunk, room) if decoder else chunk[:room]
        if len(body) > MAX_RESPONSE_BYTES:
            return None
        if decoder and decoder.unused_data:
            raise httpx.DecodingError("Unexpected data after gzip stream.")
    if decoder and not decoder.eof:
        raise httpx.DecodingError("Incomplete gzip stream.")
    return bytes(body)


@ComponentBase.register_type(ToolBase, "ContextDevSearchTool")
class ContextDevSearchTool(ToolBase):
    """Search the web using Context.dev, a third-party service.

    This optional community package requires a Context.dev API key and
    account credits. Context.dev operates the index, ranks the results and
    selects highlights. Each search sends the query and search settings to
    Context.dev over HTTPS. Only submit text approved for external sharing.

    Keep the key out of prompts and logs. It is excluded from serialized
    tool settings and must be supplied again when restoring the tool.
    """

    name: str = "ContextDevSearchTool"
    description: str = (
        "Send a public query to Context.dev for URLs and highlights."
    )
    type: Literal["ContextDevSearchTool"] = "ContextDevSearchTool"
    api_key: SecretStr = Field(repr=False, exclude=True, min_length=1)
    model_config = ConfigDict(hide_input_in_errors=True)
    parameters: list[Parameter] = Field(
        default_factory=lambda: [
            Parameter(
                name="query",
                input_type="string",
                description="Web search query",
                required=True,
            ),
            Parameter(
                name="limit",
                input_type="integer",
                description="Number of results, from 1 to 100 (default 10)",
                required=False,
            ),
        ]
    )

    def __call__(self, query: str, limit: int = 10) -> dict[str, Any]:
        """Query the third-party Context.dev API using account credits.

        The provider receives the query, limit and web index settings.
        Treat returned links and excerpts as untrusted web content. This
        tool preserves provider order and does not verify the linked pages.
        Responses are limited to 2 MiB after decompression.

        Args:
            query (str): Nonempty public-web query, up to 500 characters.
            limit (int): Requested result count, from 1 to 100.

        Returns:
            dict: Results containing URL, title, description, and Highlights.

        Raises:
            ValueError: If the query, limit, or credential is invalid.
            RuntimeError: If the provider request or response fails, or the
                decoded response is larger than 2 MiB.
        """
        if not isinstance(query, str) or not query.strip() or len(query) > 500:
            raise ValueError("query must contain between 1 and 500 characters")
        if type(limit) is not int or not 1 <= limit <= 100:
            raise ValueError("limit must be an integer from 1 to 100")
        key = self.api_key.get_secret_value()
        if not key or "${" in key or any(not 33 <= ord(c) <= 126 for c in key):
            raise ValueError("api_key must be a bound, nonblank credential")

        status = None
        body = None
        try:
            with (
                httpx.Client(timeout=60.0, follow_redirects=False) as client,
                client.stream(
                    "POST",
                    "https://api.context.dev/v1/search",
                    headers={
                        "Authorization": "Bearer "
                        + self.api_key.get_secret_value(),
                        "Accept-Encoding": "gzip",
                    },
                    json={
                        "query": query,
                        "index": {"id": "web", "highlights": {}},
                        "limit": limit,
                    },
                ) as response,
            ):
                if response.status_code == 200:
                    body = _read_body(response)
                status = response.status_code
        except (httpx.HTTPError, zlib.error):
            pass
        if status is None:
            raise RuntimeError("Context search request failed.")
        if status != 200:
            raise RuntimeError(f"Context search failed (HTTP {status}).")
        if body is None:
            raise RuntimeError("Context search response is too large.")

        payload = None
        try:
            payload = json.loads(body)
        except ValueError:
            pass
        if not isinstance(payload, dict) or not isinstance(
            payload.get("results"), list
        ):
            raise RuntimeError("Context search returned an invalid response.")
        results = []
        for item in payload["results"][:limit]:
            if not isinstance(item, dict):
                raise RuntimeError(
                    "Context search returned an invalid response."
                )
            url, title, description = (
                item.get("url"),
                item.get("title", ""),
                item.get("description", ""),
            )
            highlights = item.get("highlights", [])
            parsed_url = None
            if isinstance(url, str):
                try:
                    parsed_url = urlsplit(url)
                    _ = parsed_url.port
                except ValueError:
                    parsed_url = None
            if (
                not isinstance(url, str)
                or parsed_url is None
                or parsed_url.scheme not in {"http", "https"}
                or not parsed_url.hostname
                or any(
                    c.isspace() or ord(c) < 32 or ord(c) == 127 for c in url
                )
                or not isinstance(title, str)
                or not isinstance(description, str)
                or not isinstance(highlights, list)
                or not all(isinstance(passage, str) for passage in highlights)
            ):
                raise RuntimeError(
                    "Context search returned an invalid response."
                )
            results.append(
                {
                    "url": url,
                    "title": title,
                    "description": description,
                    "highlights": highlights,
                }
            )
        return {"results": results}
