from swarmauri_authoritystrategy_broker import (
    BrokerAuthorityStrategy,
    BrokerVerifier,
)


def connect(authenticated_client):
    return (
        BrokerAuthorityStrategy(client=authenticated_client),
        BrokerVerifier(authenticated_client),
    )
