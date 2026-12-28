"""Shared helpers for GitLab OAuth user login implementations."""

from __future__ import annotations

from typing import Any, Callable, Mapping, Optional
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from pydantic import ConfigDict, Field, SecretBytes, SecretStr

from swarmauri_retry_http import RetryingAsyncClient
from swarmauri_base.auth_idp import (
    make_pkce_pair,
    sign_state,
    verify_state,
)


class GitLabOAuthLoginMixin:
    """Reusable PKCE, token exchange, and profile helpers for GitLab logins."""

    model_config = ConfigDict(extra="forbid", arbitrary_types_allowed=True)

    base_url: str
    client_id: str
    client_secret: SecretStr
    redirect_uri: str
    state_secret: SecretBytes
    scope: str = Field(default="read_user")
    api_base: Optional[str] = Field(default=None)
    http_client_factory: Callable[[], RetryingAsyncClient] = Field(
        default=RetryingAsyncClient, exclude=True, repr=False
    )

    def _client_secret_value(self) -> str:
        return self.client_secret.get_secret_value()

    def _state_secret_value(self) -> bytes:
        return self.state_secret.get_secret_value()

    def _authorization_endpoint(self) -> str:
        return f"{self.base_url.rstrip('/')}/oauth/authorize"

    def _token_endpoint(self) -> str:
        return f"{self.base_url.rstrip('/')}/oauth/token"

    def _api_base_url(self) -> str:
        return self.api_base or f"{self.base_url.rstrip('/')}/api/v4"

    async def _auth_payload(self) -> Mapping[str, str]:
        verifier, challenge = make_pkce_pair()
        state = sign_state(self._state_secret_value(), {"verifier": verifier})
        params = {
            "response_type": "code",
            "client_id": self.client_id,
            "redirect_uri": self.redirect_uri,
            "scope": self.scope,
            "state": state,
            "code_challenge": challenge,
            "code_challenge_method": "S256",
        }
        parts = urlsplit(self._authorization_endpoint())
        endpoint_params = [
            (key, value)
            for key, value in parse_qsl(parts.query, keep_blank_values=True)
            if key not in params
        ]
        query = urlencode([*endpoint_params, *params.items()])
        url = urlunsplit(
            (
                parts.scheme,
                parts.netloc,
                parts.path,
                query,
                parts.fragment,
            )
        )
        return {"url": url, "state": state, "verifier": verifier}

    async def _exchange_tokens(
        self, code: str, state: str
    ) -> Mapping[str, Any]:
        payload = verify_state(self._state_secret_value(), state)
        form = {
            "grant_type": "authorization_code",
            "code": code,
            "redirect_uri": self.redirect_uri,
            "client_id": self.client_id,
            "client_secret": self._client_secret_value(),
            "code_verifier": payload["verifier"],
        }
        async with self.http_client_factory() as client:
            response = await client.post_retry(
                self._token_endpoint(),
                data=form,
                headers={"Accept": "application/json"},
            )
            response.raise_for_status()
            return response.json()

    async def _fetch_profile(self, access_token: str) -> Mapping[str, Any]:
        headers = {
            "Authorization": f"Bearer {access_token}",
            "Accept": "application/json",
        }
        api_base = self._api_base_url()
        async with self.http_client_factory() as client:
            response = await client.get_retry(
                f"{api_base}/user", headers=headers
            )
            response.raise_for_status()
            profile = response.json()
        email = profile.get("public_email") or profile.get("email")
        if email and not profile.get("email"):
            profile["email"] = email
        return profile


__all__ = ["GitLabOAuthLoginMixin"]
