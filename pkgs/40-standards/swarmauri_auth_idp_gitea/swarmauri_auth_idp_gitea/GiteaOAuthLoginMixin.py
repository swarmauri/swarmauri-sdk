"""Shared helpers for Gitea OAuth user login implementations."""

from __future__ import annotations

from typing import Any, Callable, Mapping, Optional
from urllib.parse import urlencode, urlsplit, urlunsplit

from pydantic import ConfigDict, Field, PrivateAttr, SecretBytes, SecretStr

from swarmauri_retry_http import RetryingAsyncClient
from swarmauri_base.auth_idp import (
    make_pkce_pair,
    sign_state,
    verify_state,
)


class GiteaOAuthLoginMixin:
    """PKCE, HTTP, and profile helpers reused by Gitea OAuth logins."""

    model_config = ConfigDict(extra="forbid")

    base_url: str
    client_id: str
    client_secret: SecretStr
    redirect_uri: str
    state_secret: SecretBytes
    scope: str = Field(default="read:user")
    api_base: Optional[str] = Field(default=None)

    _http_client_factory: Callable[[], RetryingAsyncClient] = PrivateAttr(
        default=RetryingAsyncClient
    )

    def _client_secret_value(self) -> str:
        return self.client_secret.get_secret_value()

    def _state_secret_value(self) -> bytes:
        return self.state_secret.get_secret_value()

    def _authorization_endpoint(self) -> str:
        return f"{self.base_url.rstrip('/')}/login/oauth/authorize"

    def _token_endpoint(self) -> str:
        return f"{self.base_url.rstrip('/')}/login/oauth/access_token"

    def _api_base_url(self) -> str:
        return self.api_base or f"{self.base_url.rstrip('/')}/api/v1"

    async def _auth_payload(self) -> Mapping[str, str]:
        verifier, challenge = make_pkce_pair()
        state = sign_state(self._state_secret_value(), {"verifier": verifier})
        query = urlencode(
            {
                "response_type": "code",
                "client_id": self.client_id,
                "redirect_uri": self.redirect_uri,
                "scope": self.scope,
                "state": state,
                "code_challenge": challenge,
                "code_challenge_method": "S256",
            }
        )
        parts = urlsplit(self._authorization_endpoint())
        merged_query = f"{parts.query}&{query}" if parts.query else query
        url = urlunsplit(
            (
                parts.scheme,
                parts.netloc,
                parts.path,
                merged_query,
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
        async with self._http_client_factory() as client:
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
        async with self._http_client_factory() as client:
            response = await client.get_retry(
                f"{api_base}/user", headers=headers
            )
            response.raise_for_status()
            profile = response.json()
            if not profile.get("email"):
                try:
                    emails_response = await client.get_retry(
                        f"{api_base}/user/emails", headers=headers
                    )
                    emails_response.raise_for_status()
                    emails = emails_response.json()
                    if isinstance(emails, list) and emails:
                        primary = next(
                            (
                                entry
                                for entry in emails
                                if entry.get("primary")
                                and entry.get("verified")
                            ),
                            None,
                        )
                        fallback = primary or emails[0]
                        if isinstance(fallback, Mapping):
                            email = fallback.get("email")
                            if email:
                                profile.setdefault("email", email)
                except Exception:  # pragma: no cover - best effort lookup
                    pass
        return profile


__all__ = ["GiteaOAuthLoginMixin"]
