import ipaddress
import socket
from typing import Any, ClassVar, Dict, List, Literal, Optional
from urllib.parse import urlsplit

import httpx
from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tools.ToolBase import ToolBase

from swarmauri_parameter_default.Parameter import Parameter


@ComponentBase.register_type(ToolBase, "JSONRequestsTool")
class JSONRequestsTool(ToolBase):
    """
    A tool that leverages the `httpx` library to perform HTTP operations.

    Attributes:
        name (str): The name of the tool.
        description (str): A brief description of what the tool does.
        allowed_origins (frozenset[str]): Exact origins approved by the host.
        allowed_methods (frozenset[str]): HTTP methods approved by the host.
        allowed_headers (frozenset[str]): Request headers approved by the host.
    """

    name: str = "JSONRequestsTool"
    type: Literal["JSONRequestsTool"] = "JSONRequestsTool"
    description: Optional[str] = (
        "A tool for making HTTP requests using the `httpx` library."
    )
    allowed_origins: frozenset[str] = frozenset()
    allowed_methods: frozenset[Literal["get", "post", "put", "delete"]] = (
        frozenset({"get"})
    )
    allowed_headers: frozenset[str] = frozenset({"accept", "content-type"})
    parameters: List[Parameter] = Field(
        default_factory=lambda: [
            Parameter(
                name="method",
                input_type="string",
                description=(
                    "An application-authorized HTTP method ('get', 'post', "
                    "'put', or 'delete')."
                ),
                required=True,
                enum=["get", "post", "put", "delete"],
            ),
            Parameter(
                name="url",
                input_type="string",
                description=(
                    "A URL within an application-configured allowed origin."
                ),
                required=True,
            ),
            Parameter(
                name="params",
                input_type="object",
                description="The query parameters to include in the request.",
                required=False,
            ),
            Parameter(
                name="data",
                input_type="object",
                description=(
                    "The form data to include in the request (used in POST "
                    "and "
                    "PUT)."
                ),
                required=False,
            ),
            Parameter(
                name="json",
                input_type="object",
                description=(
                    "The JSON data to include in the request (used in POST "
                    "and "
                    "PUT)."
                ),
                required=False,
            ),
            Parameter(
                name="headers",
                input_type="object",
                description="Additional headers to include in the request.",
                required=False,
            ),
        ]
    )

    # Reusable HTTP client; allows injection of a custom transport for testing.
    client: httpx.Client = Field(default_factory=httpx.Client, exclude=True)

    _DEFAULT_PORTS: ClassVar[Dict[str, int]] = {"http": 80, "https": 443}
    _FORBIDDEN_HEADERS: ClassVar[frozenset[str]] = frozenset(
        {
            "connection",
            "content-length",
            "host",
            "proxy-authenticate",
            "proxy-authorization",
            "te",
            "trailer",
            "transfer-encoding",
            "upgrade",
        }
    )

    @classmethod
    def _parse_origin(
        cls, url: str, *, configured_origin: bool = False
    ) -> tuple[str, str, int]:
        """Return a canonical HTTP origin, hostname, and port."""
        if not isinstance(url, str) or any(
            ord(character) < 32 or ord(character) == 127 or character == "\\"
            for character in url
        ):
            raise ValueError(
                "HTTP URLs must be plain strings without controls"
            )

        try:
            parsed = urlsplit(url)
            port = parsed.port
        except ValueError as exc:
            raise ValueError(
                "HTTP URL has an invalid port or address"
            ) from exc

        scheme = parsed.scheme.lower()
        raw_host = parsed.hostname
        if (
            scheme not in cls._DEFAULT_PORTS
            or raw_host is None
            or parsed.username is not None
            or parsed.password is not None
            or "%" in raw_host
        ):
            raise ValueError(
                "HTTP URLs require an http or https origin without credentials"
            )
        if configured_origin and (
            parsed.path not in ("", "/") or parsed.query or parsed.fragment
        ):
            raise ValueError(
                "Allowed origins must not include paths or queries"
            )

        raw_host = raw_host.rstrip(".")
        if not raw_host:
            raise ValueError("HTTP URLs require a hostname")
        try:
            host = ipaddress.ip_address(raw_host).compressed
        except ValueError:
            try:
                host = raw_host.encode("idna").decode("ascii").lower()
            except UnicodeError as exc:
                raise ValueError("HTTP URL has an invalid hostname") from exc

        effective_port = (
            port if port is not None else cls._DEFAULT_PORTS[scheme]
        )
        authority = f"[{host}]" if ":" in host else host
        if effective_port != cls._DEFAULT_PORTS[scheme]:
            authority = f"{authority}:{effective_port}"
        return f"{scheme}://{authority}", host, effective_port

    @staticmethod
    def _validate_public_destination(host: str, port: int) -> None:
        """Reject destinations resolving to any non-public IP address."""
        try:
            addresses = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
        except OSError as exc:
            raise ValueError("HTTP destination could not be resolved") from exc
        if not addresses:
            raise ValueError("HTTP destination could not be resolved")

        for address_info in addresses:
            address = address_info[4][0].split("%", 1)[0]
            try:
                parsed_address = ipaddress.ip_address(address)
            except ValueError as exc:
                raise ValueError(
                    "HTTP destination resolved to an invalid IP address"
                ) from exc
            if (
                isinstance(parsed_address, ipaddress.IPv6Address)
                and parsed_address.ipv4_mapped is not None
            ):
                parsed_address = parsed_address.ipv4_mapped
            if not parsed_address.is_global:
                raise ValueError(
                    "HTTP destination must resolve only to public IP addresses"
                )

    def _validate_request(
        self,
        method: str,
        url: str,
        headers: Optional[Dict[str, str]],
    ) -> None:
        """Enforce the instance's network, method, and header policy."""
        if method not in self.allowed_methods:
            raise ValueError(f"HTTP method is not allowed: {method}")

        requested_origin, host, port = self._parse_origin(url)
        configured_origins = {
            self._parse_origin(origin, configured_origin=True)[0]
            for origin in self.allowed_origins
        }
        if requested_origin not in configured_origins:
            raise ValueError(
                "HTTP destination is outside the configured allowed origins"
            )

        allowed_headers = {header.lower() for header in self.allowed_headers}
        for header in headers or {}:
            normalized_header = header.strip().lower()
            if (
                normalized_header in self._FORBIDDEN_HEADERS
                or normalized_header not in allowed_headers
            ):
                raise ValueError(f"HTTP header is not allowed: {header}")

        self._validate_public_destination(host, port)

    def get(
        self,
        url: str,
        params: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
    ) -> httpx.Response:
        """
        Perform an HTTP GET request.

        Args:
            url (str): The URL to send the GET request to.
            params (Optional[Dict[str, Any]]): The query parameters to include
            in the request.
            headers (Optional[Dict[str, str]]): Additional headers to include
            in the request.

        Returns:
            httpx.Response: The response object from the GET request.
        """
        self._validate_request("get", url, headers)
        response = self.client.get(
            url,
            params=params,
            headers=headers,
            follow_redirects=False,
        )
        # Raise an HTTPStatusError for bad responses (4xx and 5xx)
        response.raise_for_status()
        return response

    def post(
        self,
        url: str,
        data: Optional[Dict[str, Any]] = None,
        json: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
    ) -> httpx.Response:
        """
        Perform an HTTP POST request.

        Args:
            url (str): The URL to send the POST request to.
            data (Optional[Dict[str, Any]]): The form data to include in the
            request.
            json (Optional[Dict[str, Any]]): The JSON data to include in the
            request.
            headers (Optional[Dict[str, str]]): Additional headers to include
            in the request.

        Returns:
            httpx.Response: The response object from the POST request.
        """
        self._validate_request("post", url, headers)
        response = self.client.post(
            url,
            data=data,
            json=json,
            headers=headers,
            follow_redirects=False,
        )
        # Raise an HTTPStatusError for bad responses (4xx and 5xx)
        response.raise_for_status()
        return response

    def put(
        self,
        url: str,
        data: Optional[Dict[str, Any]] = None,
        json: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
    ) -> httpx.Response:
        """
        Perform an HTTP PUT request.

        Args:
            url (str): The URL to send the PUT request to.
            data (Optional[Dict[str, Any]]): The form data to include in the
            request.
            json (Optional[Dict[str, Any]]): The JSON data to include in the
            request.
            headers (Optional[Dict[str, str]]): Additional headers to include
            in the request.

        Returns:
            httpx.Response: The response object from the PUT request.
        """
        self._validate_request("put", url, headers)
        response = self.client.put(
            url,
            data=data,
            json=json,
            headers=headers,
            follow_redirects=False,
        )
        # Raise an HTTPStatusError for bad responses (4xx and 5xx)
        response.raise_for_status()
        return response

    def delete(
        self, url: str, headers: Optional[Dict[str, str]] = None
    ) -> httpx.Response:
        """
        Perform an HTTP DELETE request.

        Args:
            url (str): The URL to send the DELETE request to.
            headers (Optional[Dict[str, str]]): Additional headers to include
            in the request.

        Returns:
            httpx.Response: The response object from the DELETE request.
        """
        self._validate_request("delete", url, headers)
        response = self.client.delete(
            url, headers=headers, follow_redirects=False
        )
        # Raise an HTTPStatusError for bad responses (4xx and 5xx)
        response.raise_for_status()
        return response

    def __call__(self, method: str, url: str, **kwargs) -> Dict[str, Any]:
        """
        Calls the appropriate HTTP method (GET, POST, PUT, DELETE) based on the
        method argument.

        Args:
            method (str): The HTTP method to use ('get', 'post', 'put',
            'delete').
            url (str): The URL for the request.
            **kwargs: Additional keyword arguments passed to the respective
            method.

        Returns:
            httpx.Response: The response object from the HTTP request.
        """
        method = method.lower()
        if method == "get":
            response = self.get(url, **kwargs)
        elif method == "post":
            response = self.post(url, **kwargs)
        elif method == "put":
            response = self.put(url, **kwargs)
        elif method == "delete":
            response = self.delete(url, **kwargs)
        else:
            raise ValueError(f"Unsupported HTTP method: {method}")

        try:
            return response.json()
        except httpx.HTTPStatusError:
            # If JSON parsing fails, return the raw text and some metadata
            return {
                "status_code": response.status_code,
                "headers": dict(response.headers),
                "content": response.text,
            }
