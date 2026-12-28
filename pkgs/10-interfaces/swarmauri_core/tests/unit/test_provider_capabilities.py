"""Ensure narrower consumers can reuse the original providers."""

import pytest
from swarmauri_core.crypto.ICrypto import ICrypto, IEncryption, IKeyWrapping
from swarmauri_core.key_providers import (
    IKeyProvider,
    IKeyLookup,
    IKeyAdministration,
)
from swarmauri_core.signing import (
    ISigning,
    IByteSigning,
    IDigestSigning,
    IStreamSigning,
)


@pytest.mark.unit
def test_provider_contracts():
    assert issubclass(ISigning, IByteSigning)
    assert issubclass(ISigning, IDigestSigning)
    assert issubclass(ISigning, IStreamSigning)
    assert IByteSigning.__abstractmethods__ == {"sign_bytes", "verify_bytes"}
    assert issubclass(ICrypto, IEncryption)
    assert issubclass(ICrypto, IKeyWrapping)
    assert issubclass(IKeyProvider, IKeyLookup)
    assert issubclass(IKeyProvider, IKeyAdministration)
    assert not issubclass(IKeyLookup, IKeyAdministration)
