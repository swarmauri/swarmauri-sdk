import pytest

from swarmauri_base.authenticators import AuthenticatorBase


class Auth(AuthenticatorBase):
    async def authenticate(self, request):
        raise PermissionError


@pytest.mark.unit
def test_safe():
    x = Auth(client="canary")
    assert (
        x.resource == "Authenticator"
        and "canary" not in repr(x) + x.model_dump_json()
    )
    with pytest.raises(ValueError):
        Auth(password="canary")
