"""Acquire delegated credentials through a remote authorization broker."""

from .BrokerAuthorityStrategy import (
    BrokerAuthorityStrategy,
    BrokerVerifier,
    DelegationBroker,
)

__version__ = "0.1.0"
__all__ = ["BrokerAuthorityStrategy", "BrokerVerifier", "DelegationBroker"]
